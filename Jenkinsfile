pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                bat 'python --version'
                bat 'python -m py_compile app.py'
                echo 'Build OK'
            }
        }

        stage('Test') {
            steps {
                bat 'python -m unittest discover -s tests -v'
            }
        }

        stage('Deploy') {
            steps {
                bat 'docker --version'
                bat 'python app.py > deploy_output.txt'
                bat 'type deploy_output.txt'
                echo 'Deploy de prueba OK'
            }
        }
    }

    post {
        success {
            echo 'Pipeline finalizado correctamente'
        }
        failure {
            echo 'Pipeline falló: revisar la consola'
        }
    }
}