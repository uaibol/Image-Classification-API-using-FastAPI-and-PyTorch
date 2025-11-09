import torch
from torchvision import models, transforms
from PIL import Image
import io

model = models.resnet18(weights="IMAGENET1K_V1")
model.eval()

preprocess = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
])

def predict_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes))
    input_tensor = preprocess(image).unsqueeze(0)
    with torch.no_grad():
        outputs = model(input_tensor)
    _, predicted = outputs.max(1)
    return predicted.item()
