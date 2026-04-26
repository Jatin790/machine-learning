# create a virtual enviromentOn Mac and Window.

# Mac
python -m venv venv_name

# activate the venv_name
source /venv_name/bin/activate

# Window
python -m venv venv_name
python -m venv "pml" (project ml)

# activate the venv_name
./venv_name/Scripts/activate
./pml/Scripts/activate

# Terminal - is to see the list of files
clear - clear the terminal 

# check the libraries in this enviroment
pip3 list 

# Install the backend depeendcies from requirements.txt
cd backend

pip install -r requiredments.txt

python -m data.data_and_save - only to test load_data function - optional

python -m train_and_save - this is important

curl -fsSL https://claude.ai/install.sh | bash

https://bybcroft.net/llm

# to run your backend
python -m app


Invoke-RestMethod -Uri "http://127.0.0.1:5000/predict" -Method Post -ContentType "application/json" -Body '{"total_bill":25.5,"sex":"Male","smoker":"No","day":"Friday","time":"Dinner","size":2}'


# to run your frontend
in a new terminal
cd frontend
python -m streamlit run app.py
pip install -r requiredments.txt