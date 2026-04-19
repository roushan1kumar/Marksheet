import torch
import torch.nn as nn
from torchvision import models, transforms

class CNNFeatureExtractor:

    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        self.model = models.mobilenet_v2(weights="IMAGENET1K_V1")
        self.model.classifier = nn.Identity()

        self.model.to(self.device)
        self.model.eval()

        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor()
        ])

    def extract(self, img):
        img = self.transform(img).unsqueeze(0).to(self.device)

        with torch.no_grad():
            feat = self.model(img)

        return feat.cpu().numpy()