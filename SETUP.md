# Local setup (Windows / PyCharm)

## 1. Clone this branch

Clone the repository branch `fix/add-simplejwt-dependency`:

```powershell
git clone --branch fix/add-simplejwt-dependency https://github.com/elmyrza07/mounth_6hw.git
cd mounth_6hw
```

## 2. Create a fresh virtual environment

Do not copy a `.venv` folder from another project.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 3. Configure PyCharm

Open the cloned `mounth_6hw` folder. Select the interpreter:

`<project>\\.venv\\Scripts\\python.exe`

If PyCharm asks for an interpreter, choose the existing environment and point it to that file.

## 4. Check and run Django

```powershell
python manage.py check
python manage.py migrate
python manage.py runserver
```

The repository includes `djangorestframework-simplejwt` in `requirements.txt`. The existing authentication endpoints have not been converted to JWT in this setup change; adding the package alone does not change the project's authentication behavior.
