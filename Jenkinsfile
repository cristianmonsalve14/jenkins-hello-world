pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\cmbud\\AppData\\Local\\Programs\\Python\\Python312\\python.exe'
    }

    stages {
        stage('Build') {
            steps {
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m py_compile app.py'
                echo 'Build OK'
            }
        }

        stage('Test') {
            steps {
                bat '"%PYTHON%" -m unittest discover -s tests -v'
            }
        }

        stage('Deploy') {
            steps {
                bat 'docker --version'
                bat '"%PYTHON%" app.py > deploy_output.txt'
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