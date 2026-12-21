import unittest
import struct
import zlib
from pathlib import Path
import numpy as np
from astropy.io import fits
import preprocess as p

ROOT=Path(__file__).resolve().parent

class PreprocessTests(unittest.TestCase):
    def test_png_contains_measured_pixels_and_transparency(self):
        with fits.open(ROOT/'tests/fixtures/rdra/rdra_row_0001.fits',memmap=False) as h:
            image=np.asarray(h['IMAGE'].data,dtype=float)[18:22,19:23]
        self.assertTrue(np.isnan(image).any())
        finite=image[np.isfinite(image)]
        low,high=float(finite.min()),float(finite.max())
        png=p.grayscale_png(image,low,high)
        self.assertEqual(png[:8],b'\x89PNG\r\n\x1a\n')
        pos=8; data=b''
        while pos<len(png):
            n=struct.unpack('>I',png[pos:pos+4])[0]; kind=png[pos+4:pos+8]
            if kind==b'IDAT': data+=png[pos+8:pos+8+n]
            pos+=12+n
        raw=zlib.decompress(data)
        width,height=image.shape[1],image.shape[0]
        self.assertEqual(len(raw),height*(width*2+1))
        flipped=image[::-1]
        for y in range(height):
            row=raw[y*(width*2+1)+1:(y+1)*(width*2+1)]
            for x in range(width):
                gray,alpha=row[x*2],row[x*2+1]
                if np.isfinite(flipped[y,x]):
                    expected=int(np.rint(np.clip((flipped[y,x]-low)/(high-low),0,1)*255))
                    self.assertEqual(alpha,255)
                    self.assertEqual(gray,expected)
                else:
                    self.assertEqual(alpha,0)
    def test_unavailable_channels_not_enabled(self):
        channels=[{'global_channel':1},{'global_channel':2}]
        result=p.channel_states(channels,[{'global_channel':1,'asset':'real.png'}])
        self.assertEqual(result[0]['observation_indices'],[0])
        self.assertEqual(result[1]['observation_indices'],[])
if __name__=='__main__': unittest.main()
