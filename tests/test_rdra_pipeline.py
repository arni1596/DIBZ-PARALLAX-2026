"""Malformed test copies are negative fixtures, never display observations."""
import json,sys,unittest,tempfile,subprocess
from pathlib import Path
import numpy as np
from astropy.io import fits
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_rdra import validate_hdus,check,InvestigationInputError,ROOT
class RdraPipelineTests(unittest.TestCase):
 def make_copy(self):
  with fits.open(ROOT/'tests/fixtures/rdra/rdra_row_0001.fits',memmap=False) as h:return fits.HDUList([e.copy() for e in h])
 def test_real_slice_roundtrip_and_quality(self):self.assertEqual(check()['status'],'PASS')
 def test_preparation_reproduces_versioned_assets_offline(self):
  work=ROOT/'.test-work';work.mkdir(exist_ok=True)
  with tempfile.TemporaryDirectory(dir=work,prefix='rdra-') as temp:
   out=Path(temp);self.assertTrue(out.resolve().is_relative_to(work.resolve()))
   subprocess.run([sys.executable,str(ROOT/'scripts/prepare_rdra.py'),'--output',str(out),'--report',str(out/'processing.json')],check=True,capture_output=True,text=True)
   pinned=ROOT/'public/investigations/rdra-v1'
   for source in pinned.iterdir():
    fresh=out/source.name
    if source.suffix in {'.f32','.u32','.u8'}:
     self.assertEqual(source.read_bytes(),fresh.read_bytes(),source.name)
    elif source.suffix=='.f64':
     got=np.fromfile(fresh,dtype='<f8'); have=np.fromfile(source,dtype='<f8')
     np.testing.assert_allclose(got,have,rtol=0,atol=1e-9,err_msg=source.name)
    elif source.suffix=='.png':
     np.testing.assert_array_equal(np.array(Image.open(fresh)),np.array(Image.open(source)),err_msg=source.name)
    elif source.suffix=='.json':
     self.assertEqual(self.stable(json.loads(fresh.read_text())),self.stable(json.loads(source.read_text())),source.name)
    else:
     self.fail('Unexpected prepared asset: '+source.name)
   regenerated=json.loads((out/'manifest.json').read_text())
   for observation in regenerated['observations']:
    for asset in observation['assets'].values():
     payload=(out/Path(asset['path']).name).read_bytes()
     self.assertEqual(len(payload),asset['byteLength'],asset['path'])
     self.assertEqual(__import__('hashlib').sha256(payload).hexdigest(),asset['sha256'],asset['path'])
 def stable(self,value):
  if isinstance(value,dict):
   return {k:self.stable(v) for k,v in value.items() if k not in {'sha256','byteLength'}}
  if isinstance(value,list): return [self.stable(v) for v in value]
  return value
 def test_missing_flags_fails(self):
  h=self.make_copy();del h['FLAGS']
  with self.assertRaisesRegex(InvestigationInputError,'FLAGS'):validate_hdus(h)
 def test_variance_shape_fails(self):
  h=self.make_copy();h['VARIANCE'].data=np.ones((2,2),dtype='f4')
  with self.assertRaisesRegex(InvestigationInputError,'dimensions'):validate_hdus(h)
 def test_noninteger_flags_fail(self):
  h=self.make_copy();h['FLAGS'].data=h['FLAGS'].data.astype('f4')
  with self.assertRaisesRegex(InvestigationInputError,'integer'):validate_hdus(h)
 def test_missing_timestamp_fails(self):
  h=self.make_copy();del h['IMAGE'].header['DATE-OBS']
  with self.assertRaisesRegex(InvestigationInputError,'identity'):validate_hdus(h)
 def test_wrong_units_fail(self):
  h=self.make_copy();h['IMAGE'].header['BUNIT']='counts'
  with self.assertRaisesRegex(InvestigationInputError,'units'):validate_hdus(h)
if __name__=='__main__':unittest.main(verbosity=2)
