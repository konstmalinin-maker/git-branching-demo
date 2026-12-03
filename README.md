# git-branching-demo

Практическая работа №11: GitFlow, Trunk-Based и Pull Request workflow.

Учебный пример, не готовая система авторизации или платежей. Пароль из
методички является тестовым значением. Модуль оплаты только возвращает текст.

    python3 -m unittest discover -v
    ENABLE_PAYMENT=false python3 -c 'from payment import process_payment; print(process_payment(250))'
    ENABLE_PAYMENT=true python3 -c 'from payment import process_payment; print(process_payment(250))'
