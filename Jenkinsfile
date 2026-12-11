
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'tp4-application'
    }

    stages {

        stage('Recuperation du code') {
            steps {
                checkout scm
            }
        }

        stage('Construction de l image Docker') {
            steps {
                script {
                    sh 'docker build -t tp4-application:${BUILD_NUMBER} .'
                }
            }
        }

        stage('Tests unitaires') {
            steps {
                sh 'docker run --rm tp4-application:${BUILD_NUMBER} python -m unittest -v'
            }
        }

        stage('Publication sur Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKERHUB_USER',
                        passwordVariable: 'DOCKERHUB_TOKEN'
                    )
                ]) {
                    sh '''
                        echo "$DOCKERHUB_TOKEN" | docker login -u "$DOCKERHUB_USER" --password-stdin

                        docker tag tp4-application:${BUILD_NUMBER} "$DOCKERHUB_USER/tp4-application:${BUILD_NUMBER}"
                        docker tag tp4-application:${BUILD_NUMBER} "$DOCKERHUB_USER/tp4-application:latest"

                        docker push "$DOCKERHUB_USER/tp4-application:${BUILD_NUMBER}"
                        docker push "$DOCKERHUB_USER/tp4-application:latest"

                        docker logout
                    '''
                }
            }
        }

       
stage('Deploiement de test') {
    steps {
        withCredentials([
            usernamePassword(
                credentialsId: 'dockerhub-creds',
                usernameVariable: 'DOCKERHUB_USER',
                passwordVariable: 'DOCKERHUB_TOKEN'
            )
        ]) {
            sh '''
                docker pull "$DOCKERHUB_USER/tp4-application:latest"

                docker rm -f app-staging || true

                docker run -d \
                    --name app-staging \
                    --restart unless-stopped \
                    -p 8081:5000 \
                    "$DOCKERHUB_USER/tp4-application:latest"
            '''
        }
    }
}

    }

    post {
        success {
            emailext(
                to: '003bnb@gmail.com',
                subject: "SUCCES - ${env.JOB_NAME} - Build #${env.BUILD_NUMBER}",
                body: """
Bonjour,

La pipeline CI/CD s'est executee avec succes.

Projet : ${env.JOB_NAME}
Build : #${env.BUILD_NUMBER}
Statut : SUCCES

Consultez les details :
${env.BUILD_URL}

Cordialement,
Jenkins
"""
            )
        }

        failure {
            emailext(
                to: '003bnb@gmail.com',
                subject: "ECHEC - ${env.JOB_NAME} - Build #${env.BUILD_NUMBER}",
                body: """
Bonjour,

La pipeline CI/CD a echoue.

Projet : ${env.JOB_NAME}
Build : #${env.BUILD_NUMBER}
Statut : ECHEC

Consultez les details :
${env.BUILD_URL}

Cordialement,
Jenkins
"""
            )
        }
    }

}
