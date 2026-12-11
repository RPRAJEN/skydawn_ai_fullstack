1. Create a new project named "skydawn_ai_fullstack".
2. cd skydawn_ai_fullstack
3. to create folder structure execute python file "python .\create_project.py"
4. ###============Create Python environment===========
5. cd backend
6. python -m venv venv
7. venv\Scripts\activate
8. To install libraries run command "pip install -r requirements.txt".
###===========train the models:====================
9. run the train_model file "python training/train_model.py"
10. Then start FastAPI: "uvicorn app.main:app --reload"
###===========Frontend development – ReactJS=======
11. Open another terminal. Navigate to the main project folder:
    D:\skydawn_ai_fullstack
12. Create ReactJS application using Vite: by using command "npm create vite@latest frontend -- --template react"
    it will ask below
    Which linter to use?
    select ESLint
    Add Vite DevTools?
    select No
    Install with npm and start now?
    select Yes
    it will run react application open "http://localhost:5173/" in browser
13. open another terminal cd frontend run "D:\skydawn_ai_fullstack>cd frontend"
14. run "D:\skydawn_ai_fullstack\frontend>npm install
15. run "D:\skydawn_ai_fullstack\frontend>npm install axios
16. Create API integration Create frontend/src/api.js file.
17. Create ReactJS dashboard Create frontend/src/App.jsx file.
18. Create dashboard styling Create frontend/src/App.css file.
19. Check React entry point Open frontend/src/main.jsx file
