Create a new project named "skydawn_ai_fullstack".
cd skydawn_ai_fullstack
to create folder structure execute python file "python .\create_project.py"
###============Create Python environment===========
cd backend
python -m venv venv
venv\Scripts\activate
To install libraries run command "pip install -r requirements.txt".
###===========train the models:====================
run the train_model file "python training/train_model.py"
Then start FastAPI: "uvicorn app.main:app --reload"
###===========Frontend development – ReactJS=======
Open another terminal. Navigate to the main project folder:
D:\skydawn_ai_fullstack
Create ReactJS application using Vite: by using command "npm create vite@latest frontend -- --template react"
    it will ask below
    Which linter to use?
    select ESLint
    Add Vite DevTools?
    select No
    Install with npm and start now?
    select Yes
    it will run react application open "http://localhost:5173/" in browser
open another terminal cd frontend run "D:\skydawn_ai_fullstack>cd frontend"
run "D:\skydawn_ai_fullstack\frontend>npm install
run "D:\skydawn_ai_fullstack\frontend>npm install axios
Create API integration Create frontend/src/api.js file.
Create ReactJS dashboard Create frontend/src/App.jsx file.
Create dashboard styling Create frontend/src/App.css file.
Check React entry point Open frontend/src/main.jsx file
