import streamlit as st
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image

st.title('مصنّف التمر السعودي')
st.write('ارفع صورة تمرة، والنموذج بيقول لك نوعها: عجوة، خلاص، أو سكري')

classes = ['ajwa', 'khalas', 'sukari']
arabic_names = {
    'ajwa': 'عجوة',
    'khalas': 'خلاص',
    'sukari': 'سكري',
}

@st.cache_resource
def load_model():
    model = models.resnet18(weights=None)
    model.fc = nn.Linear(model.fc.in_features, 3)
    model.load_state_dict(torch.load('tamr_model_100.pth', map_location='cpu'))
    model.eval()
    return model

model = load_model()
st.success('تم تحميل النموذج')
uploaded_file = st.file_uploader(
    'اختر صورة تمرة',
    type=['jpg', 'jpeg', 'png', 'jfif']
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert('RGB')
    st.image(image, caption='الصورة المرفوعة', use_container_width=True)
    predict_transform = transforms.Compose([
        transforms.Resize((128, 128)),
        transforms.ToTensor(),
    ])

    image_tensor = predict_transform(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = torch.softmax(outputs, dim=1)[0]

    best = probabilities.argmax().item()
    best_class = classes[best]
    best_percent = probabilities[best].item() * 100

    st.subheader(f'النوع الأقرب: {arabic_names[best_class]}')
    st.write(f'نسبة الثقة: {best_percent:.2f}%')

    for i, class_name in enumerate(classes):
        percent = probabilities[i].item() * 100
        st.write(f'{arabic_names[class_name]}: {percent:.2f}%')
        st.progress(int(percent))    