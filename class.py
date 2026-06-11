pipeline {
    agent any

    stages {
        stage('Compile') {
            steps {
                echo 'system compiled'
            }
        }
        stage('Junit') {
            steps {
                echo 'Junit checked'
            }
        }
        stage('Quality') {
            steps {
                echo 'Quality checked'
            }
        }
        stage('Deploy') {
            steps {
                echo 'deploy successfully'
            }
        }
    }

    post {
        always {
            echo 'always'
        }
        failure {
            echo 'it is failed'
        }
        success {
            echo 'it is success'
        }
        changed {
            echo 'it is changed'
        }
        unstable {
            echo 'it is unstable'
        }
    }
}
