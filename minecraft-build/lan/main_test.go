package main

import (
	"crypto/sha256"
	"errors"
	"fmt"
	"os"
	"strings"
	"testing"
)

const testPlan = `{"format":1,"asset":"tile","at":[1,2,3],"turn":0,"palette":[["stone_brick_slab",{"minecraft:vertical_half":"top"},0]],"cells":[[1,1,3,-2],[1,2,3,0],[1,3,3,-1]]}`

func TestInvalid(t *testing.T) {
	for _, s := range []string{
		strings.Replace(testPlan, "stone_brick_slab", "stone replace", 1),
		strings.Replace(testPlan, "stone_brick_slab", "air", 1),
		strings.Replace(testPlan, "top", "top] run kill", 1),
		strings.Replace(testPlan, "1,3,3", "1,2,3", 1),
		strings.Replace(testPlan, "1,3,3", "1,320,3", 1),
		strings.Replace(testPlan, "1,1,3", "1,1,5", 1),
	} {
		if _, e := parse([]byte(s), "stone"); e == nil {
			t.Fatal(s)
		}
	}
}
func TestGuard(t *testing.T) {
	s, e := parse([]byte(testPlan), "stone")
	if e != nil {
		t.Fatal(e)
	}
	key := fmt.Sprintf("%x", sha256.Sum256([]byte("world:"+s.digest+":stone")))
	never := func(lines []string) error { t.Fatal("unexpected command"); return nil }
	if s.execute("apply", "world", "different", key, true, never) == nil ||
		s.execute("apply", "world", "world", key, false, never) == nil ||
		s.execute("apply", "world", "world", "stale", true, never) == nil {
		t.Fatal("guard")
	}
	calls := 0
	fail := func(lines []string) error {
		calls++
		if len(lines) != 3 || strings.Contains(strings.Join(lines, " "), "setblock") {
			t.Fatal("wrote before full preflight")
		}
		return errors.New("occupied")
	}
	if s.execute("apply", "world", "world", key, true, fail) == nil || calls != 1 {
		t.Fatal("conflict")
	}
	var sent []string
	send := func(lines []string) error { sent = append(sent, lines...); return nil }
	if e := s.execute("apply", "world", "world", key, true, send); e != nil {
		t.Fatal(e)
	}
	if len(sent) != 7 || !strings.HasSuffix(sent[3], `run setblock 1 2 3 stone_brick_slab ["minecraft:vertical_half"="top"] keep`) || !strings.Contains(sent[5], "testforblock 1 2 3 stone_brick_slab") {
		t.Fatal(sent)
	}
}
func TestExportedPlan(t *testing.T) {
	path := os.Getenv("MB_TEST_PLAN")
	raw := []byte(testPlan)
	if path != "" {
		var err error
		raw, err = os.ReadFile(path)
		if err != nil {
			t.Fatal(err)
		}
	}
	s, e := parse(raw, "stone")
	if e != nil {
		t.Fatal(e)
	}
	for _, mode := range []string{"check", "write", "verify"} {
		n := 0
		err := s.pass(mode, func(lines []string) error {
			for _, line := range lines {
				n++
				if !strings.HasPrefix(line, "/execute unless entity @e[") {
					t.Fatal(line)
				}
				if mode == "write" {
					if !strings.Contains(line, " run setblock ") || !strings.HasSuffix(line, " keep") {
						t.Fatal(line)
					}
				} else if !strings.Contains(line, " run testforblock ") {
					t.Fatal(line)
				}
			}
			return nil
		})
		if err != nil || mode == "write" && n != s.count || mode != "write" && n != len(s.plan.Cells) {
			t.Fatal(mode, n, err)
		}
	}
}
