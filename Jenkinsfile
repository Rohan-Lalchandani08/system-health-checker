pipeline {
    agent any
    triggers { pollSCM('H/5 * * * *') }
    stages {
        stage('Test') {
            steps { bat 'python -m unittest -v' }
        }
        stage('Health report') {
            steps { bat 'python health.py 90 > report.txt' }
        }
    }
    post {
        always {
            bat 'if exist report.txt type report.txt'
            archiveArtifacts artifacts: 'report.txt', allowEmptyArchive: true
        }
    }
}