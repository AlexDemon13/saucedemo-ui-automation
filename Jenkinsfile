
pipeline {
    agent {
        label 'python'
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    parameters {
        string(name: 'BASE_URL', defaultValue: 'https://www.saucedemo.com/', description: 'Адрес тестируемого сайта')
        string(name: 'BROWSER_VERSION', defaultValue: '160.0', description: 'Версия Chrome')
        string(name: 'SELENOID_URL', defaultValue: 'https://selenoid.qa.guru/wd/hub', description: 'Адрес Selenoid')
        string(name: 'SELENOID_USER', defaultValue: '', description: 'Логин Selenoid')
        password(name: 'SELENOID_PASSWORD', defaultValue: '', description: 'Пароль Selenoid')

        booleanParam(name: 'ENABLE_VIDEO', defaultValue: true, description: 'Запись видео')
        booleanParam(name: 'ENABLE_VNC', defaultValue: true, description: 'Включить VNC')

        choice(name: 'TEST_MARKER', choices: ['all', 'smoke', 'positive', 'negative'], description: 'Группа тестов')

        string(name: 'TELEGRAM_CHAT_ID', defaultValue: '', description: 'ID Telegram-чата')
        password(name: 'TELEGRAM_BOT_TOKEN', defaultValue: '', description: 'Токен Telegram-бота')
    }

    environment {
        REMOTE = 'true'
        STANDARD_USER = 'standard_user'
        LOCKED_USER = 'locked_out_user'
        PASSWORD = 'secret_sauce'
        BROWSER = 'chrome'
        HEADLESS = 'false'
    }

    stages {
        stage('Подготовка окружения') {
            steps {
                sh '''
                    set +x

                    rm -rf allure-results reports
                    mkdir -p allure-results reports

                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Запуск автотестов') {
            steps {
                sh '''
                    set +x

                    if [ "$TEST_MARKER" = "all" ]; then
                        .venv/bin/python -m pytest tests/ -v \
                            --alluredir=allure-results \
                            --junitxml=reports/junit.xml
                    else
                        .venv/bin/python -m pytest tests/ -v \
                            -m "$TEST_MARKER" \
                            --alluredir=allure-results \
                            --junitxml=reports/junit.xml
                    fi
                '''
            }
        }
    }

    post {
        always {
            sh '''
                set +x

                mkdir -p allure-results

                cat > allure-results/environment.properties <<EOF
Project=SauceDemo UI Automation
Base.URL=$BASE_URL
Browser=$BROWSER
Browser.Version=$BROWSER_VERSION
Resolution=1920x1080
Remote=$REMOTE
Selenoid=$SELENOID_URL
Video=$ENABLE_VIDEO
VNC=$ENABLE_VNC
Test.Marker=$TEST_MARKER
Python=$(python3 --version)
CI=Jenkins
EOF
            '''

            junit allowEmptyResults: true, testResults: 'reports/junit.xml'

            allure([
                includeProperties: false,
                jdk: '',
                results: [[path: 'allure-results']]
            ])

            script {
                env.BUILD_RESULT = currentBuild.currentResult
            }

            sh '''
                set +x

                if [ -n "$TELEGRAM_BOT_TOKEN" ] && [ -n "$TELEGRAM_CHAT_ID" ]; then
                    if [ ! -x .venv/bin/python ]; then
                        echo "Python environment is unavailable"
                        exit 0
                    fi

                    .venv/bin/python - <<'PY'
import os
import requests
import xml.etree.ElementTree as ET

total = passed = failed = skipped = 0

if os.path.exists("reports/junit.xml"):
    root = ET.parse("reports/junit.xml").getroot()
    cases = list(root.iter("testcase"))

    total = len(cases)
    failed = sum(
        case.find("failure") is not None
        or case.find("error") is not None
        for case in cases
    )
    skipped = sum(
        case.find("skipped") is not None
        for case in cases
    )
    passed = total - failed - skipped

percentage = round(passed / total * 100, 1) if total else 0

message = (
    "SauceDemo UI Automation\\n\\n"
    f"Статус: {os.getenv('BUILD_RESULT')}\\n"
    f"Сборка: #{os.getenv('BUILD_NUMBER')}\\n\\n"
    f"Всего тестов: {total}\\n"
    f"Успешно: {passed}\\n"
    f"Ошибки: {failed}\\n"
    f"Пропущено: {skipped}\\n"
    f"Процент прохождения: {percentage}%\\n\\n"
    f"Jenkins: {os.getenv('BUILD_URL')}\\n"
    f"Allure: {os.getenv('BUILD_URL')}allure/"
)

try:
    response = requests.post(
        f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
        json={
            "chat_id": os.environ["TELEGRAM_CHAT_ID"],
            "text": message
        },
        timeout=30
    )

    if response.ok:
        print("Telegram notification sent successfully")
    else:
        print(f"Telegram HTTP status: {response.status_code}")

except requests.RequestException:
    print("Не удалось отправить уведомление в Telegram")
PY
                else
                    echo "Telegram notifications are not configured"
                fi
            '''
        }
    }
}
