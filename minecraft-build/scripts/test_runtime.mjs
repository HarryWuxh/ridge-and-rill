// Execute the exact installed JS modules with an in-memory server double, not a game.
import vm from "node:vm";
import assert from "node:assert/strict";
import fs from "node:fs";

const { main, library, cases } = JSON.parse(fs.readFileSync(0, "utf8"));
let receive, current, occupied=false, missing=false, writes=0, unsupported=false;
const cells = new Map(), support = new Set(), messages=[];
const key = ({x,y,z}) => [x,y,z].join(",");
const dimension = {
    id:"minecraft:overworld",
    getEntities() { return occupied ? [{}] : []; },
    getBlock(pos) {
        if (missing) return undefined;
        const id=key(pos);
        const initial=cells.get(id);
        const typeId=initial?.id ?? (support.has(id)?"minecraft:stone":"minecraft:air");
        return {isAir:typeId==="minecraft:air",typeId,permutation:initial,
                setPermutation(perm) {assert(!cells.has(id));cells.set(id,perm);writes++;}};
    }
};
class Player {
    constructor(id) {this.id=id;this.playerPermissionLevel=2;this.dimension=dimension;this.isValid=true;}
    sendMessage(m){messages.push(m);}
}
const p=new Player("builder");
const system={
    currentTick:0, runJob(job){assert(!current);current=job;},
    afterEvents:{scriptEventReceive:{subscribe(cb){receive=cb;}}}
};
const api={Player,PlayerPermissionLevel:{Operator:2},system,BlockPermutation:{
    resolve(id,states){
        if(unsupported) throw Error("not available");
        return {id,states,getState(name){return this.states[name];}};
    }
}};
const ctx=vm.createContext({});
const server=new vm.SyntheticModule(Object.keys(api),function(){
    for(const [k,v] of Object.entries(api)) this.setExport(k,v);
},{context:ctx});
const data=new vm.SourceTextModule(library,{context:ctx});
const script=new vm.SourceTextModule(main,{context:ctx});
await script.link(id=>{
    if(id==="@minecraft/server") return server;
    if(id==="./library.js") return data;
    throw Error("external import "+id);
});
await script.evaluate();
assert.equal(current,undefined);
assert.equal(receive instanceof Function || typeof receive==="function",true);
function drain(){
    let n=0;
    while(current) {
        assert(++n<100000);
        if(current.next().done) current=undefined;
        system.currentTick++;
    }
}
function event(action,message,player=p,defer=false){
    messages.length=0;
    receive({id:"mb:"+action,message,sourceEntity:player});
    if(!defer) drain();
    return messages.join("\n");
}
function setup(model){
    cells.clear();support.clear();writes=0;
    for(const [x,y,z,i] of model.cells) if(i===-2||i===-3) support.add([x,y,z].join(","));
    return [model.asset,model.turn,...model.at].join(" ");
}
function checked(msg){
    const res=event("check",msg);
    assert.match(res,/mb:apply /);
    return res.split("mb:apply ")[1];
}
let msg=setup(cases[0]);
assert.match(event("apply","invalid BACKUP"), /Repeat check/);
p.playerPermissionLevel=1;assert.equal(event("check",msg),"");p.playerPermissionLevel=2;
dimension.id="minecraft:nether";assert.equal(event("check",msg),"");dimension.id="minecraft:overworld";
occupied=true;assert.match(event("check",msg),/Move entities/);occupied=false;
missing=true;assert.match(event("check",msg),/Unloaded/);missing=false;
unsupported=true;assert.match(event("check",msg),/not available/);unsupported=false;
support.clear();assert.match(event("check",msg),/Check support/);setup(cases[0]);
let code=checked(msg);
assert.match(event("apply",code,new Player("stranger")),/Repeat check/);
code=checked(msg);system.currentTick+=2500;assert.match(event("apply",code),/Repeat check/);
code=checked(msg);
const conflict=cases[0].cells.find(c=>c[3]>=0).slice(0,3).join(",");
cells.set(conflict,{id:"minecraft:chest"});
assert.match(event("apply",code),/Occupied/);assert.equal(cells.get(conflict).id,"minecraft:chest");
assert.equal(writes,0);
setup(cases[0]);code=checked(msg);event("apply",code,p,true);event("stop","now");assert.equal(writes,0);

for (const model of cases) {
    const input=setup(model);
    const cmd=checked(input);
    assert.equal(writes,0);
    const res=event("apply",cmd);
    assert.match(res,/Readback OK/);
    let count=0;
    for(const [x,y,z,i] of model.cells) {
        if(i<0) continue;
        count++;
        const [name,states]=model.palette[i], actual=cells.get([x,y,z].join(","));
        assert.equal(actual?.id,"minecraft:"+name);
        assert.equal(JSON.stringify(actual.states),JSON.stringify(states));
    }
    assert.equal(count,writes);
    assert.match(event("verify",input),/Readback OK/);
    assert.match(event("apply",cmd),/Repeat check/);
    cells.delete(cells.keys().next().value);
    assert.match(event("verify",input),/Mismatch/);
    assert.equal(writes,count);
}
console.log("Passed: "+cases.length+" JS/plan comparisons and safety cases. Simulated only.");
