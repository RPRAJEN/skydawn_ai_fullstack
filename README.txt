1. ###============Create Python environment===========
2. cd backend
3. python -m venv venv
4. venv\Scripts\activate
5. To install libraries run command "pip install -r requirements.txt".
###===========train the models:====================
6. run the train_model file "python training/train_model.py"
7. Then start FastAPI: "uvicorn app.main:app --reload"
###===========Frontend development – ReactJS=======
8. Open another terminal. Navigate to the main project folder:
    D:\skydawn_ai_fullstack
9. Create ReactJS application using Vite: by using command "npm create vite@latest frontend -- --template react"
    it will ask below
    Which linter to use?
    select ESLint
    Add Vite DevTools?
    select No
    Install with npm and start now?
    select Yes
    it will run react application open "http://localhost:5173/" in browser
10. open another terminal cd frontend run "D:\skydawn_ai_fullstack>cd frontend"
11. run "D:\skydawn_ai_fullstack\frontend>npm install
12. run "D:\skydawn_ai_fullstack\frontend>npm install axios

#===================AI ChatBot Implementation steps#=========================
1. D:\WorkingProjects\Python\skydawn_ai_fullstack\backend>venv\Scripts\activate
2. (venv) D:\WorkingProjects\Python\skydawn_ai_fullstack\backend>pip install openai python-dotenv
3. open root folder and run pip install python-dotenv ()"skydawn_ai_fullstack>pip install python-dotenv")
4. Create skydawn_ai_fullstack/.env and this in your file "OPENAI_API_KEY=your_actual_api_key_here"
5. Replace the example value with your own key.
6. run pip install openai
7. run backend "uvicorn app.main:app --reload"
8. run fromend "npm run dev"
