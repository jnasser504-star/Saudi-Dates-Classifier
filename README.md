git add .
[README.md](https://github.com/user-attachments/files/36986983/README.md)
# Saudi Dates Classifier | مصنّف التمر السعودي

تطبيق ذكاء اصطناعي يصنّف صور التمر السعودي إلى ثلاثة أنواع: عجوة، خلاص، وسكري.

**جرّب التطبيق:** https://saudi-dates-classifier-ffikwzy6cqndo6chb7gnfy.streamlit.app/

## البيانات
جمعت البيانات بنفسي، 88 صورة:
- عجوة: 30 صورة
- سكري: 30 صورة
- خلاص: 28 صورة

تقسيم البيانات: 70 صورة للتدريب و18 صورة للاختبار.

## النموذج
- PyTorch
- ResNet18 مع Transfer Learning
- Data Augmentation خفيف: قلب أفقي وتدوير بسيط

## التجارب والنتائج
| التجربة | Accuracy |
| --- | --- |
| بدون Augmentation | 88.89% |
| Augmentation قوي مع ColorJitter | 72.22% |
| Augmentation خفيف بدون ColorJitter | 100% |

اكتشفت أن تغيير اللون بـ ColorJitter يضر التصنيف، لأن لون التمرة هو أهم علامة تفرّق بين الخلاص والسكري.

## اختبار صور جديدة
اختبرت النموذج بصور لم يرها من قبل:
- سكري: 99.96%
- خلاص: 99.95%
- عجوة: 99.97%

## التقنيات
Python, PyTorch, TorchVision, Streamlit, Pillow

## التشغيل محلياً
pip install -r requirements.txt
streamlit run app.py

## المطور
جميل سعد | Jameel
