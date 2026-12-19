from pathlib import Path
import sys,json,torch,numpy as np
from PIL import Image
root=Path('/mnt/g/AI_Tools/SAM2')
sys.path.insert(0,str(root/'src'))
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor
im=Image.open(sys.argv[1]).convert('RGB')
out=Path(sys.argv[2])
boxes=json.loads(Path(sys.argv[3]).read_text(encoding="utf-8-sig"))
assert torch.cuda.is_available()
model=build_sam2("configs/sam2.1/sam2.1_hiera_t.yaml",str(root/'sam2.1_hiera_tiny.pt'),device='cuda')
predictor=SAM2ImagePredictor(model)
out.mkdir(exist_ok=False)
scores={}
with torch.inference_mode():
 predictor.set_image(np.array(im))
 for name,rect in boxes.items():
  assert name.replace('_','').isalnum()
  masks,score,_=predictor.predict(box=np.array(rect)*[im.width,im.height,im.width,im.height],multimask_output=False)
  mask=Image.fromarray((255*masks[0]).astype('uint8'))
  assert mask.getbbox()
  mask.save(out/(name+'.png'))
  rgba=im.copy();rgba.putalpha(mask);rgba.crop(mask.getbbox()).save(out/(name+'_crop.png'))
  scores[name]=dict(confidence=float(score[0]),pixels=int(masks[0].sum()),bbox=mask.getbbox())
print(scores)
(out/'prediction.json').write_text(json.dumps(scores,indent=2))
