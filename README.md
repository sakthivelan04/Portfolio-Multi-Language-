# 🌍 Multilingual Portfolio – Django  

A personal **Portfolio website** built with **Django**, featuring:  
- 🌐 **Internationalization (i18n)** support for multiple languages  
- 🖼️ Responsive Bootstrap 5 UI  
- 🎯 Project showcase with external links  
- 📧 Contact section  

---

## 🚀 Features  

- ✅ Display personal portfolio with projects and contact info  
- ✅ Multi-language support using Django’s translation system  
- ✅ Language switcher in the UI  
- ✅ Bootstrap 5 styling with responsive layout  
- ✅ SEO-friendly meta tags  

---

## 📂 Project Structure  

project/

│── app1/

│ ├── templates/app1/

│ │ └── index.html

│ ├── views.py

│ ├── urls.py

│ └── static/

│ ├── css/style.css

│ └── images

│

│── locale/ # Translation files (.po/.mo)

│── project/

│ ├── settings.py

│ ├── urls.py

│ └── wsgi.py

│

│── manage.py

---


## 🪟 Windows

- Go to the official gettext for Windows page:
👉 https://mlocati.github.io/articles/gettext-iconv-windows.html

- Download the latest gettext-tools.zip (not the developer SDK).

---
## 🌍 Translation (i18n)

- This project supports multiple languages.

  Add/Update Translations:

```
python manage.py makemessages --all

```
Edit .po files inside locale/ folder

Compile translations:

```
python manage.py compilemessages
```

Run migrations
```
python manage.py makemigrations
python manage.py migrate
```

Run development server
```
python manage.py runserver
```
## 📸 Screenshots Portfolio Home Page

**Language Switcher Example**

**Tamil**

![Tamil](static/images/a1.png)

**French**

![French](static/images/a2.png)

**English**

![English](static/images/a3.png)


| Language / Technology | Icon                                                                                                             |
| --------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Python                | ![Python](https://img.shields.io/badge/Python-3670A0?style=for-the-badge\&logo=python\&logoColor=ffdd54)         |
| Django                | ![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge\&logo=django\&logoColor=white)          |
| HTML5                 | ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge\&logo=html5\&logoColor=white)             |
| CSS3                  | ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge\&logo=css3\&logoColor=white)                |
| Bootstrap 5           | ![Bootstrap](https://img.shields.io/badge/Bootstrap-563D7C?style=for-the-badge\&logo=bootstrap\&logoColor=white) |        


## 📬 Connect With Me 

- Instagram: [![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=social&logo=instagram)](https://www.instagram.com/ultimate_fire04?igsh=MTV2eTI5bDN5Mmlzbg==)  

- LinkedIn: [![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?&style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sakthi-velan-t-3a7185251?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app) 

- GitHub: [![GitHub](https://img.shields.io/badge/GitHub-%23181717.svg?&style=for-the-badge&logo=github&logoColor=white)](https://github.com/sakthivelan04)  