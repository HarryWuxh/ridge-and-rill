// Optional Bedrock LAN adapter for a single owner-authorised, already loaded site.
// No discovery, account files, chat relay, teleportation, arbitrary commands or deletion.
package main

import (
	"bytes"
	"context"
	"crypto/sha256"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"net/netip"
	"os"
	"regexp"
	"sort"
	"strings"
	"time"

	"github.com/google/uuid"
	"github.com/sandertv/gophertunnel/minecraft"
	"github.com/sandertv/gophertunnel/minecraft/protocol"
	"github.com/sandertv/gophertunnel/minecraft/protocol/login"
	"github.com/sandertv/gophertunnel/minecraft/protocol/packet"
)

type Plan struct {
	Format        int
	Asset, Source string
	At            []int
	Turn          int
	Palette       [][]any
	Cells         [][]int
}
type Site struct {
	plan              Plan
	blocks            []string
	base, box, digest string
	count             int
}

var simple = regexp.MustCompile("^[a-z][a-z0-9_]{0,62}$")
var stateKey = regexp.MustCompile("^(minecraft:)?[a-z][a-z0-9_]*$")
var foundation = regexp.MustCompile("^(stone|stone_bricks|smooth_stone|cobblestone|grass_block|dirt|andesite|polished_andesite|deepslate|brick_block|calcite|quartz_block|smooth_quartz|[a-z_]+_(log|planks))$")

func formatBlock(row []any) (string, error) {
	if len(row) != 3 {
		return "", errors.New("bad palette row")
	}
	name, _ := row[0].(string)
	states, ok := row[1].(map[string]any)
	if !ok || !simple.MatchString(name) || strings.Contains(name, "command_block") || regexp.MustCompile("^(air|structure_void|water|flowing_water|lava|flowing_lava|fire|tnt|portal|end_portal|barrier|structure_block|jigsaw)$").MatchString(name) {
		return "", errors.New("invalid material")
	}
	fields := []string{}
	for key, v := range states {
		if !stateKey.MatchString(key) {
			return "", errors.New("bad state key")
		}
		switch t := v.(type) {
		case bool:
		case float64:
			if t != float64(int32(t)) {
				return "", errors.New("invalid number")
			}
		case string:
			if !simple.MatchString(t) {
				return "", errors.New("invalid state value")
			}
		default:
			return "", errors.New("unknown state")
		}
		val, _ := json.Marshal(v)
		fields = append(fields, fmt.Sprintf("%q=%s", key, val))
	}
	sort.Strings(fields)
	if len(fields) > 0 {
		name += " [" + strings.Join(fields, ",") + "]"
	}
	return name, nil
}

func parse(raw []byte, base string) (Site, error) {
	var s Site
	d := json.NewDecoder(bytes.NewReader(raw))
	d.DisallowUnknownFields()
	if d.Decode(&s.plan) != nil || d.Decode(new(any)) != io.EOF || s.plan.Format != 1 || len(s.plan.Cells) == 0 || len(s.plan.Cells) > 250000 || !foundation.MatchString(base) {
		return s, errors.New("invalid plan or base")
	}
	s.digest = fmt.Sprintf("%x", sha256.Sum256(raw))
	s.base = base
	for _, row := range s.plan.Palette {
		cmd, err := formatBlock(row)
		if err != nil {
			return s, err
		}
		s.blocks = append(s.blocks, cmd)
	}
	seen := map[[3]int]int{}
	lo := [3]int{30000000, 320, 30000000}
	hi := [3]int{-30000000, -65, -30000000}
	for _, c := range s.plan.Cells {
		if len(c) != 4 || c[0] <= -29999984 || c[0] >= 29999984 || c[1] < -64 || c[1] > 319 || c[2] <= -29999984 || c[2] >= 29999984 || c[3] < -4 || c[3] >= len(s.blocks) {
			return s, errors.New("invalid site cell")
		}
		point := [3]int{c[0], c[1], c[2]}
		if _, ok := seen[point]; ok {
			return s, errors.New("duplicate target")
		}
		seen[point] = c[3]
		if c[3] >= 0 {
			s.count++
		}
		for k := range lo {
			lo[k] = min(lo[k], c[k])
			hi[k] = max(hi[k], c[k])
		}
	}
	supports, wet := 0, 0
	for p, i := range seen {
		if i == -4 {
			wet++
		}
		if i != -2 && i != -3 {
			continue
		}
		supports++
		if i == -2 {
			p[1]++
		} else {
			p[1]--
		}
		if j, ok := seen[p]; !ok || j < 0 {
			return s, errors.New("invalid bearing")
		}
	}
	if s.count == 0 || supports == 0 || hi[0]-lo[0] > 192 || hi[2]-lo[2] > 192 {
		return s, errors.New("empty or oversized site or no support")
	}
	s.box = fmt.Sprintf("@e[x=%d,y=%d,z=%d,dx=%d,dy=%d,dz=%d]", lo[0]-2, lo[1]-2, lo[2]-2, hi[0]-lo[0]+4, hi[1]-lo[1]+4, hi[2]-lo[2]+4)
	fmt.Printf("bounds %v to %v; %d writes; %d checks; deferred water=%d; plan=%s\n", lo, hi, s.count, len(seen), wet, s.digest)
	return s, nil
}

type runner func(lines []string) error

func (s Site) pass(mode string, send runner) error {
	batch := []string{}
	for _, c := range s.plan.Cells {
		pos := fmt.Sprintf("%d %d %d", c[0], c[1], c[2])
		i := c[3]
		guard := "/execute unless entity " + s.box + " run "
		var cmd string
		if mode == "write" {
			if i < 0 {
				continue
			}
			cmd = guard + "setblock " + pos + " " + s.blocks[i] + " keep"
		} else {
			material := "air"
			if i == -2 || i == -3 {
				material = s.base
			}
			if mode == "verify" && i >= 0 {
				material = s.blocks[i]
			}
			cmd = guard + "testforblock " + pos + " " + material
		}
		batch = append(batch, cmd)
		if len(batch) == 32 || mode == "write" && len(batch) == 8 {
			if err := send(batch); err != nil {
				return err
			}
			batch = nil
		}
	}
	if len(batch) > 0 {
		return send(batch)
	}
	return nil
}
func (s Site) execute(mode, identity, expected, confirm string, backup bool, send runner) error {
	if identity == "" || identity != expected {
		return errors.New("wrong world; identify and compare world first")
	}
	token := fmt.Sprintf("%x", sha256.Sum256([]byte(identity+":"+s.digest+":"+s.base)))
	switch mode {
	case "verify":
		return s.pass("verify", send)
	case "check":
		if err := s.pass("check", send); err != nil {
			return err
		}
		fmt.Println("Clear. After approval and backup, confirm:", token)
		return nil
	case "apply":
		if !backup || confirm != token {
			return errors.New("missing backup acknowledgement or wrong confirmation")
		}
		if err := s.pass("check", send); err != nil {
			return err
		}
		if err := s.pass("write", send); err != nil {
			return fmt.Errorf("partial or unknown result; stop and inspect before any retry: %w", err)
		}
		time.Sleep(2 * time.Second)
		return s.pass("verify", send)
	}
	return errors.New("unknown action")
}

func exchange(c *minecraft.Conn, lines []string) error {
	if err := c.SetReadDeadline(time.Now().Add(10 * time.Second)); err != nil {
		return err
	}
	pending := map[uuid.UUID]string{}
	for _, cmd := range lines {
		u := uuid.New()
		pending[u] = cmd
		if err := c.WritePacket(&packet.CommandRequest{CommandLine: cmd, Version: "latest", CommandOrigin: protocol.CommandOrigin{Origin: protocol.CommandOriginPlayer, UUID: u}}); err != nil {
			return err
		}
	}
	if err := c.Flush(); err != nil {
		return err
	}
	for len(pending) > 0 {
		pk, err := c.ReadPacket()
		if err != nil {
			return err
		}
		switch v := pk.(type) {
		case *packet.UpdateAbilities:
			if v.AbilityData.EntityUniqueID == c.GameData().EntityUniqueID && v.AbilityData.PlayerPermissions != 2 {
				return errors.New("builder permission changed")
			}
		case *packet.ChangeDimension, *packet.Respawn:
			return errors.New("dimension or spawn changed")
		case *packet.CommandOutput:
			id := v.CommandOrigin.UUID
			cmd, ok := pending[id]
			if !ok {
				continue
			}
			if v.SuccessCount == 0 {
				return fmt.Errorf("guard or command failed: %s", cmd)
			}
			delete(pending, id)
		}
	}
	return nil
}

func waitOperator(c *minecraft.Conn) error {
	fmt.Println("LocalBuilder not yet an operator. Waiting up to 60s for owner action. No permissions will be changed by this program.")
	if err := c.SetReadDeadline(time.Now().Add(60 * time.Second)); err != nil {
		return err
	}
	for {
		pk, err := c.ReadPacket()
		if err != nil {
			return err
		}
		switch v := pk.(type) {
		case *packet.ChangeDimension, *packet.Respawn:
			return errors.New("dimension or spawn changed")
		case *packet.UpdateAbilities:
			if v.AbilityData.EntityUniqueID == c.GameData().EntityUniqueID && v.AbilityData.PlayerPermissions == 2 {
				return nil
			}
		}
	}
}

func run() error {
	host := flag.String("server", "", "explicit private IPv4:port")
	mode := flag.String("mode", "", "identify, check, apply or verify")
	path := flag.String("plan", "", "file from scripts/build.py plan")
	expected := flag.String("world", "", "world fingerprint from identify")
	base := flag.String("base", "stone", "expected material at all bearing contacts")
	confirm := flag.String("confirm", "", "confirmation from check")
	backup := flag.Bool("backup", false, "a restorable copy exists")
	wait := flag.Bool("wait-op", false, "allow 60s for owner to grant this session operator permission")
	flag.Parse()
	ap, err := netip.ParseAddrPort(*host)
	if err != nil || !ap.Addr().Is4() || !ap.Addr().IsPrivate() || ap.Port() == 0 || flag.NArg() != 0 {
		return errors.New("need a private IPv4:port; no discovery")
	}
	var s Site
	if *mode != "identify" {
		if (*mode != "check" && *mode != "apply" && *mode != "verify") || *expected == "" || (*mode == "apply" && (!*backup || *confirm == "")) {
			return errors.New("missing mode, world, confirmation or backup")
		}
		raw, err := os.ReadFile(*path)
		if err != nil {
			return err
		}
		s, err = parse(raw, *base)
		if err != nil {
			return err
		}
	}
	ctx, cancel := context.WithTimeout(context.Background(), 30*time.Second)
	defer cancel()
	d := minecraft.Dialer{IdentityData: login.IdentityData{DisplayName: "LocalBuilder"}, DownloadResourcePack: func(uuid.UUID, string, int, int) bool { return false }}
	c, err := d.DialContext(ctx, "raknet", ap.String())
	if err != nil {
		return err
	}
	defer c.Close()
	if err = c.DoSpawnContext(ctx); err != nil {
		return err
	}
	if err = c.WritePacket(&packet.ServerBoundLoadingScreen{Type: packet.LoadingScreenTypeEnd}); err != nil {
		return err
	}
	gd := c.GameData()
	if gd.Dimension != 0 || gd.WorldName == "" || gd.LevelID == "" {
		return errors.New("requires an identified overworld with level ID")
	}
	identity := fmt.Sprintf("%x", sha256.Sum256([]byte(fmt.Sprintf("%s:%q:%q", ap, gd.WorldName, gd.LevelID))))
	fmt.Printf("world=%q fingerprint=%s permission=%d\n", gd.WorldName, identity, gd.PlayerPermissions)
	if *mode == "identify" {
		return nil
	}
	if identity != *expected {
		return errors.New("wrong world")
	}
	if gd.PlayerPermissions != 2 {
		if !*wait {
			return errors.New("LocalBuilder not an operator; no commands sent")
		}
		if err = waitOperator(c); err != nil {
			return err
		}
	}
	return s.execute(*mode, identity, *expected, *confirm, *backup, func(lines []string) error { return exchange(c, lines) })
}
func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, "STOP:", err)
		os.Exit(1)
	}
	fmt.Println("Request complete. A separate verify after reload is required for acceptance.")
}
