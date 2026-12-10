pipeline {
    agent any

    environment {
        PYTHON = "C:\\Users\\sowmiyaramaraj\\AppData\\Local\\Programs\\Python\\Python313\\python.exe"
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
                bat 'python --version'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Execute Tests') {
            steps {
                bat 'python -m pytest -v'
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
