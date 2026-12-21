import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';
import {contrastSettings,tone,renderPresentation,clampView} from '../src/display.ts';
const root=new URL('../public/dataset/',import.meta.url);
const manifest=JSON.parse(fs.readFileSync(new URL('image_manifest.json',root),'utf8'));
const entry=manifest.channels[0];
const image=new Float32Array(Uint8Array.from(fs.readFileSync(new URL(entry.numerical.IMAGE.path,root))).buffer);
const mask=Uint8Array.from(fs.readFileSync(new URL(entry.numerical.VISUALIZATION_MASK.path,root)));
test('asinh preserves highlight distinctions rather than applying the old clipped ceiling',()=>{
 const p={image,mask};const s=contrastSettings(p);
 let low=Infinity,high=-Infinity,mid=null;
 for(let i=0;i<image.length;i++)if(mask[i]&&Number.isFinite(image[i])){if(image[i]<low)low=image[i];if(image[i]>high){high=image[i];}if(mid===null||Math.abs(image[i]-(low+high)/2)<Math.abs(mid-(low+high)/2))mid=image[i]}
 assert.ok(tone(mid,s)<tone(high,s));assert.equal(tone(high,s),1);assert.ok(tone(low,s)<1);
});
test('bilinear display never fills excluded native pixels or mutates measurements',()=>{
 let x=0,y=0,found=false;
 for(y=0;y<266&&!found;y++)for(x=0;x<266;x++){const ids=[y*267+x,y*267+x+1,(y+1)*267+x,(y+1)*267+x+1];if(ids.some(i=>!mask[i])&&ids.some(i=>mask[i])){found=true;break}}
 assert.ok(found);
 const cropImage=new Float32Array([image[y*267+x],image[y*267+x+1],image[(y+1)*267+x],image[(y+1)*267+x+1]]);
 const cropMask=new Uint8Array([mask[y*267+x],mask[y*267+x+1],mask[(y+1)*267+x],mask[(y+1)*267+x+1]]);
 const before=[...cropImage];const rgba=renderPresentation({image:cropImage,mask:cropMask},2,2,8,true);
 for(let sy=0;sy<8;sy++)for(let sx=0;sx<8;sx++){const fy=2-.5-(sy+.5)/8*2,fx=(sx+.5)/8*2-.5;const nx=Math.max(0,Math.min(1,Math.floor(fx+.5))),ny=Math.max(0,Math.min(1,Math.floor(fy+.5)));if(!cropMask[ny*2+nx])assert.equal(rgba[(sy*8+sx)*4+3],0)}
 assert.deepEqual([...cropImage],before);
});
test('pan cannot expose space beyond image bounds at fit or zoom',()=>{assert.deepEqual(clampView({x:999,y:-999},1,600),{x:0,y:0});assert.deepEqual(clampView({x:999,y:-999},2,600),{x:300,y:-300})});
