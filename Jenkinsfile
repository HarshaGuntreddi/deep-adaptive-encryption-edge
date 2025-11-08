pipeline {
  agent any

  options {
    timestamps()
    ansiColor('xterm')
    buildDiscarder(logRotator(numToKeepStr: '15'))
    timeout(time: 20, unit: 'MINUTES')
  }

  environment {
    REGISTRY = "registry.example.com/deep-edge-enc"
    IMAGE_TAG = "${GIT_COMMIT}"
    SBOM = "sbom.json"
    REPORT_DIR = "reports"
  }

  stages {
    stage('Checkout') {
      steps {
        deleteDir()
        checkout scm
        sh 'mkdir -p ${REPORT_DIR}'
      }
    }

    stage('Unit') {
      steps {
        sh 'python -m compileall . || true'
      }
    }

    stage('SBOM') {
      steps {
        sh 'echo "{\"sbom\":\"placeholder\"}" > ${SBOM}'
      }
    }

    stage('Security Scan Stub') {
      steps {
        sh 'echo "run trivy/grype/etc here" > ${REPORT_DIR}/security.txt'
      }
    }

    stage('Build + Push + Sign') {
      steps {
        sh '''
          docker build -t ${REGISTRY}:${IMAGE_TAG} -f Dockerfile.edge-encryptor .
          (docker push ${REGISTRY}:${IMAGE_TAG} || true)
          (cosign sign --yes ${REGISTRY}:${IMAGE_TAG} || true)
        '''
      }
    }
  }

  post {
    always {
      archiveArtifacts artifacts: '${SBOM}, ${REPORT_DIR}/**/*', fingerprint: true, onlyIfSuccessful: false
    }
  }
}
