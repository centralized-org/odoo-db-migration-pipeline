pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    dockerImage = docker.build("centralized-org/odoo-migration:${env.BUILD_NUMBER}")
                }
            }
        }

        stage('Run Migration Container') {
            steps {
                script {
                    // Run container mapping workspace logs to container /app/logs
                    dockerImage.inside("-v ${WORKSPACE}/logs:/app/logs") {
                        sh 'ls -la'                // optional: verify files
                        sh 'python migration/run_migration.py'
                    }
                }
            }
        }

        stage('Archive Logs') {
            steps {
                archiveArtifacts artifacts: 'logs/*.log', fingerprint: true
            }
        }
    }

    post {
        success { echo "Migration completed successfully" }
        failure { echo "Migration failed — check archived logs" }
    }
}
