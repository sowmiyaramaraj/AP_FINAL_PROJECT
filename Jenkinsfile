pipeline {
    agent any

    environment {
<<<<<<< HEAD
        PYTHON = "C:\Users\sowmiyaramaraj\AppData\Local\Programs\Python\Python313\python.exe"
=======
        PYTHON = "C:\\Users\\sowmiyaramaraj\\AppData\\Local\\Programs\\Python\\Python313\\python.exe"
>>>>>>> d7fe4f0e3f643ce2d1f91827e378f79b0b390a99
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Fetching code from Github'
                checkout scm
            }
        }

         stage('Install Dependencies') {
            steps {
<<<<<<< HEAD
                bat 'python --version'
                bat 'python -m pip install -r requirements.txt'
=======
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m pip install -r requirements.txt'
>>>>>>> d7fe4f0e3f643ce2d1f91827e378f79b0b390a99
            }
        }

        stage('Execute Tests') {
            steps {
                bat '"%PYTHON%" -m pytest -v'
            }
        }
    }

    post {
        always {
            echo 'Automation Test Execution Completed'
            cleanWs()
        }
    }
}
