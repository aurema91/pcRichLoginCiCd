pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build & Run Tests') {
            steps {
                script {
                    sh 'docker-compose down'

                    sh 'docker-compose up --build --abort-on-container-exit --exit-code-from test-runner'
                }
            }
        }
    }

    post {
        always {
            sh 'docker-compose down'

            junit 'reports/*.xml'
        }
    }
}