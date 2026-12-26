// Manual Bedrock behavior pack. No polling, network, automatic work or clearing.
import { BlockPermutation, Player, PlayerPermissionLevel, system } from "@minecraft/server";
import { library } from "./library.js";

let pending, active;
const actions = ["check", "verify", "apply", "list", "stop"];
const names = Object.keys(library);
const assert = (ok, message) => { if (!ok) throw Error(message); };
const operator = p => p.isValid && p.playerPermissionLevel === PlayerPermissionLevel.Operator &&
    p.dimension.id === "minecraft:overworld";
const xyz = b => [b.x, b.y, b.z].join(" ");

function project(job, x, y, z) {
    const { turn, at } = job;
    if (turn === 1) [x, z] = [-z, x];
    if (turn === 2) [x, z] = [-x, -z];
    if (turn === 3) [x, z] = [z, -x];
    return { x: at[0]+x, y: at[1]+y, z: at[2]+z };
}

function prepare(input) {
    const [name, degrees, ...args] = input;
    assert(names.includes(name) && /^(0|90|180|270)$/.test(degrees) && args.length === 3 &&
        args.every(x => /^-?\d{1,8}$/.test(x)), "Usage: /scriptevent mb:check inlay 0 X Y Z");
    const model = JSON.parse(library[name]);
    const turn = Number(degrees)/90;
    const palette = model.palette.map(v => {
        const [type, states, phase] = v[turn];
        const id = "minecraft:" + type;
        return {id, states, phase, permutation: BlockPermutation.resolve(id, states)};
    });
    return {name, at:args.map(Number), turn, palette, runs:model.runs};
}

function* bounds(job) {
    let n=0, wet=0, count=0;
    const low={x:Infinity,y:Infinity,z:Infinity}, high={x:-Infinity,y:-Infinity,z:-Infinity};
    // Group by height and dependency before writing, without expanding large air masks.
    const groups = new Map();
    for (const run of job.runs) {
        const [x,y,z,len,i] = run;
        const a = project(job,x,y,z), b = project(job,x,y,z+len-1);
        for (const key of ["x","y","z"]) {
            low[key]=Math.min(low[key],a[key],b[key]);
            high[key]=Math.max(high[key],a[key],b[key]);
        }
        if (i===-4) wet+=len;
        if (i>=0) {
            n+=len;
            const phase=job.palette[i].phase;
            const key=phase*1000+(phase===1 ? -y : y);
            if (!groups.has(key)) groups.set(key,[]);
            groups.get(key).push(run);
        }
        if (++count%256===0) yield;
    }
    assert(low.y>=-64 && high.y<=319 && low.x>-29999984 && low.z>-29999984 &&
        high.x<29999984 && high.z<29999984, "Outside overworld limits");
    job.low=low; job.high=high; job.count=n; job.wet=wet;
    job.chunks=[...groups.keys()].sort((a,b)=>a-b).map(k=>groups.get(k));
}

function guard(p,job) {
    assert(operator(p) && !job.cancel, "Stopped: cancelled, dimension or permission changed");
    const a=job.low,b=job.high;
    const location={x:a.x-2,y:a.y-2,z:a.z-2};
    const volume={x:b.x-a.x+5,y:b.y-a.y+5,z:b.z-a.z+5};
    const inside=p.dimension.getEntities({location,volume});
    assert(!inside.length, "Move entities and players outside the site + 2 blocks");
}

function* pass(p,job,mode) {
    let count=0;
    const dim=p.dimension;
    const chunks=mode==="write" ? job.chunks : [job.runs];
    for (const group of chunks) for (const [x,y,z,len,i] of group) {
        for (let k=0;k<len;k++) {
            if (count%128===0) guard(p,job);
            const pos=project(job,x,y,z+k);
            const b=dim.getBlock(pos);
            const where=xyz(pos);
            assert(b, "Unloaded "+where);
            if (i===-2 || i===-3) {
                // Require a conservative, ordinary solid foundation. No auto-fill.
                assert(/^minecraft:(stone|dirt|grass_block|cobblestone|stone_bricks|andesite|polished_andesite|smooth_stone|deepslate|brick_block|calcite|quartz_block|smooth_quartz|[a-z_]+_(planks|log))$/.test(b.typeId), "Check support "+where);
            } else if (i<0 || mode==="check") {
                assert(b.isAir,"Occupied "+where);
            } else {
                const entry=job.palette[i];
                if (mode==="write") {
                    assert(b.isAir,"Changed "+where);
                    b.setPermutation(entry.permutation);
                    job.written++;
                } else {
                    assert(b.typeId===entry.id && Object.entries(entry.states).every(
                        ([key,value])=>b.permutation.getState(key)===value), "Mismatch "+where+" "+entry.id);
                }
            }
            if (++count%128===0) yield;
        }
    }
}

function* run(p,job,action) {
    job.written=0;
    try {
        if (!job.low) yield* bounds(job);
        const info=job.name+" "+xyz(job.low)+" to "+xyz(job.high)+"; "+job.count+" blocks; deferred water "+job.wet;
        p.sendMessage(info);
        if (action!=="verify") yield* pass(p,job,"check");
        if (action==="check") {
            const code=Math.random().toString(36).slice(2,10);
            pending={job,code,player:p.id,expires:system.currentTick+2400};
            p.sendMessage("Clear. Confirm scope and restorable backup first. /scriptevent mb:apply "+code+" BACKUP");
            return;
        }
        if (action==="apply") {
            yield* pass(p,job,"write");
            for (let k=0;k<10;k++) yield;
        }
        yield* pass(p,job,"verify");
        p.sendMessage("Readback OK. "+info+". Verify after reload and check boundaries.");
    } catch (e) {
        if (p.isValid) p.sendMessage("STOP after "+job.written+" writes; inspect before retry. "+e);
    } finally { active=undefined; }
}

system.afterEvents.scriptEventReceive.subscribe(e=>{
    const p=e.sourceEntity;
    if (!(p instanceof Player) || !operator(p) || !e.id.startsWith("mb:")) return;
    const action=e.id.slice(3);
    if (!actions.includes(action)) return;
    const args=e.message.trim().split(/\s+/);
    try {
        if (action==="list") {
            const page=Number(args[0]||1);
            assert(Number.isInteger(page) && page>=1 && page<=Math.ceil(names.length/10),"Invalid page");
            p.sendMessage(names.slice(10*(page-1),10*page).join(", "));
            return;
        }
        if (action==="stop") {
            pending=undefined;
            if (active) active.cancel=true;
            p.sendMessage("Stop requested. No automatic rollback.");
            return;
        }
        assert(!active, "Job already active");
        let job;
        if (action==="apply") {
            const t=pending;
            pending=undefined;
            assert(t && t.player===p.id && t.expires>=system.currentTick && args.length===2 &&
                args[0]===t.code && args[1]==="BACKUP", "Repeat check first");
            job=t.job;
        } else {
            pending=undefined;
            job=prepare(args);
        }
        active=job;
        system.runJob(run(p,job,action));
    } catch (err) { p.sendMessage(String(err)); }
});
