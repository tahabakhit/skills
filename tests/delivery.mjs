// Exercise the installed workflow body against a local Git fixture. No network or agent calls.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {realpathSync,readFileSync,lstatSync,readlinkSync,mkdtempSync,writeFileSync,rmSync} from 'node:fs';
import {isAbsolute} from 'node:path';
import {tmpdir} from 'node:os';
const root=realpathSync(mkdtempSync(tmpdir()+'/t3-deliver-'));
const git=(...args)=>execFileSync('git',['-C',root,'-c','user.name=Test','-c','user.email=test@example.org',...args],{encoding:'utf8'}).trim();
const flows={};
const Schema=new Proxy({},{get:()=>()=>({})});
const Effect={fn:f=>f,sync:f=>f};
let scenario, published;
const T3={
  workflow(n,opts,f){flows[n]=f;return n},within:(k,o,g)=>g,
  *title(){},*step(n,o,f){return f()},*stop(reason){yield {stop:reason}},
  *invoke(n,child,input){
    if(n==='implement'){
      assert.equal(child,'work-loop-draft');
      writeFileSync(root+'/target','change');
      return {outcome:'completed',value:{evidence:'tested'}};
    }
    assert.equal(child,'sol-loop');
    assert.equal(input.fix,true);
    const value={verdict:scenario==='reject'?'needs attention':'approved',snapshot:snapshot(input)};
    if(scenario==='drift')writeFileSync(root+'/target','different');
    return {outcome:'completed',value};
  },
  *agent(name,opts){
    assert.equal(name,'open-pr');
    assert.match(opts.brief,/gitleaks/);
    published++;
    git('add','target');
    git('commit','--no-gpg-sign','-qm','test');
    return {value:{blocked:'',head:git('rev-parse','HEAD'),proof:'test only',url:'https://example.org/a/b/pull/1'}};
  }
};
const src=readFileSync(new URL('../profiles/personal/t3/delivery.ts',import.meta.url),'utf8').replace(/^import .*$/gm,'');
const snapshot=Function('Schema','Effect','T3','realpathSync','readFileSync','lstatSync','readlinkSync','execFileSync','createHash','isAbsolute',src+'\nreturn snapshot;')(Schema,Effect,T3,realpathSync,readFileSync,lstatSync,readlinkSync,execFileSync,createHash,isAbsolute);
try{
  git('init','-q','-b','feature');
  git('commit','--no-gpg-sign','--allow-empty','-qm','base');
  const base=git('rev-parse','HEAD');
  git('update-ref','refs/remotes/origin/main',base);
  function run(kind,finish='pr'){
    rmSync(root+'/target',{force:true});
    scenario=kind;published=0;
    return flows.deliver({project:root,checkout:root,base,target:'main',goal:'test',finish}).next().value;
  }
  assert.equal(run('approved','local').review.verdict,'approved');assert.equal(published,0);
  assert.ok(run('reject').stop);assert.equal(published,0);
  assert.match(run('drift').stop,/changed/);assert.equal(published,0);
  assert.equal(run('approved').pr.head,git('rev-parse','HEAD'));assert.equal(published,1);
  console.log('Local, rejected, changed and simulated PR paths passed');
} finally {rmSync(root,{recursive:true,force:true})}
