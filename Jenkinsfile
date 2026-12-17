pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Nishtha1125/task-tracker-api.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Deploy to Render') {
            steps {
                withCredentials([
                    string(credentialsId: 'RENDER_DEPLOY_HOOK',
                           variable: 'RENDER_DEPLOY_HOOK')
                ]) {
                    bat 'curl -X POST "%RENDER_DEPLOY_HOOK%"'
                }
            }
        }
    }

    post {
        success {
            echo 'Project deployed successfully!'
        }

        failure {
            echo 'Pipeline failed. Please check the errors.'
        }
    }
}