pipeline {
    agent any
    environment {
        PYTHON = 'C:/Users/manoj/AppData/Local/Programs/Python/Python310/python.exe'
    }
    stages {
        stage('Test') {
            steps { bat '"%PYTHON%" -m unittest -v' }
        }
        stage('Health report') {
            steps { bat '"%PYTHON%" health.py 90 > report.txt' }
        }
    }
    post {
        always {
            bat 'if exist report.txt type report.txt'
            archiveArtifacts artifacts: 'report.txt', allowEmptyArchive: true
        }
    }
}
