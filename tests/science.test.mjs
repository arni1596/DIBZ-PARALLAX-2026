import test from 'node:test';
import assert from 'node:assert/strict';
import {classifyPixel, summarize, pixelToSky, regionIndices, validateContracts, comparisonAllowed} from '../src/science.ts';
import fs from 'node:fs';
const root=new URL('../public/dataset/',import.meta.url);
const read=n=>JSON.parse(fs.readFileSync(new URL(n,root),'utf8'));
const bundle=()=>({channels:read('channels_102.json').channels,coverage:read('channel_coverage_102.json'),manifest:read('image_manifest.json'),science:read('science_metadata.json'),report:read('processing_report.json'),verification:read('verification_results.json'),dated:read('dated_exposures.json')});
const manifest=read('image_manifest.json');
const load=e=>{const b=k=>fs.readFileSync(new URL(e.numerical[k].path,root));return {image:new Float32Array(Uint8Array.from(b('IMAGE')).buffer),hits:new Int32Array(Uint8Array.from(b('NHITS')).buffer),flags:new Int32Array(Uint8Array.from(b('FLAGS')).buffer),mask:Uint8Array.from(b('VISUALIZATION_MASK'))}};
const plane=load(manifest.channels[0]);
const find=pred=>{for(let i=0;i<plane.image.length;i++)if(pred(i))return i;throw Error('Required native fixture pixel was not found')};
const sourceOnly=find(i=>plane.mask[i]&&(plane.flags[i]&(1<<21))&&(plane.flags[i]&~(1<<21))===0);
const missing=find(i=>!Number.isFinite(plane.image[i])||plane.hits[i]<=0);
const zeroHit=find(i=>plane.hits[i]===0);
const outlier=find(i=>(plane.flags[i]&(1<<19))!==0);
const overflow=find(i=>(plane.flags[i]&(1<<1))!==0);
const eligible=find(i=>plane.mask[i]&&plane.flags[i]===0);
test('source bit alone stays eligible; missing, zero-hit and rejected flags stay distinct',()=>{
 assert.equal(classifyPixel(plane.image[sourceOnly],plane.hits[sourceOnly],plane.flags[sourceOnly]),'eligible');
 assert.equal(classifyPixel(plane.image[missing],plane.hits[missing],plane.flags[missing]),'missing');
 assert.equal(classifyPixel(plane.image[zeroHit],plane.hits[zeroHit],plane.flags[zeroHit]),'missing');
 assert.equal(classifyPixel(plane.image[outlier],plane.hits[outlier],plane.flags[outlier]),'quality-rejected');
 assert.equal(classifyPixel(plane.image[overflow],plane.hits[overflow],plane.flags[overflow]),'quality-rejected');
 assert.equal(classifyPixel(plane.image[eligible],plane.hits[eligible],plane.flags[eligible]|(1<<7)),'quality-rejected');
});
test('region means use only eligible raw values, never substitute missing values',()=>{
 const ids=[eligible,sourceOnly,outlier,missing];
 const r=summarize(plane,ids); const expected=(plane.image[eligible]+plane.image[sourceOnly])/2;
 assert.equal(r.value,expected);assert.equal(r.eligible,2);assert.equal(r.missing,1);assert.equal(r.rejected,1);
 assert.equal(summarize(plane,[outlier,missing]).value,null);
});
test('TAN reference origin and predefined regions match verified native grid',()=>{
 const d=bundle();const w=d.science.spatial.wcs_header;
 const [ra,dec]=pixelToSky(133,133,w);assert.ok(Math.abs(ra-w.CRVAL1)<1e-10);assert.ok(Math.abs(dec-w.CRVAL2)<1e-10);
 for(const [id,n] of [['target_pixel',1],['core_30arcsec',37],['central_120arcsec',553],['reference_annulus_240_360arcsec',2787],['full_frame',71289]])assert.equal(regionIndices({kind:id,x:133,y:133,radius:0},d.science).length,n);
});
test('contract joins use global IDs; mismatched wavelengths or readiness fail closed',()=>{
 const d=bundle(); validateContracts(d);d.manifest.channels.reverse();validateContracts(d);
 d.manifest.channels[0].wavelength_um+=.1;assert.throws(()=>validateContracts(d),/wavelength/i);
 const bad=bundle();bad.report.dataset_ready_for_exploratory_interface=false;assert.throws(()=>validateContracts(bad),/readiness/i);
});
test('all 55 dated pairs remain disabled despite candidate spectral screening',()=>{
 const d=bundle();assert.equal(d.dated.pairs.length,55);for(const p of d.dated.pairs)assert.equal(comparisonAllowed(p),false);
});
