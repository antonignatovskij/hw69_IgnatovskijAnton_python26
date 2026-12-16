const xhr = new XMLHttpRequest();
const answerBlock = document.getElementById('answer-p');

function showError(message) {
    answerBlock.classList.add('bg-danger-subtle', 'text-danger-emphasis');
    answerBlock.innerText = message;
}

function getValues() {
    const firstValue = document.getElementById('first').value.trim();
    const secondValue = document.getElementById('second').value.trim();

    if (firstValue === '' || secondValue === '') {
        throw new Error('Пустые поля');
    }

    const a = Number(firstValue);
    const b = Number(secondValue);

    if (Number.isFinite(a) && Number.isFinite(b)) {
        return {a, b};
    } else {
        throw new Error('Вводите только целые числа или числа с точкой');
    }
}

function onClick(event) {
    event.preventDefault();
    const button = event.currentTarget;

    xhr.abort();
    answerBlock.innerText = '';
    answerBlock.classList.remove('bg-danger-subtle', 'text-danger-emphasis');
    answerBlock.classList.remove('bg-success-subtle', 'text-success-emphasis');

    let variables;
    try {
        variables = getValues();
    } catch (error) {
        showError(error.message);
        return;
    }

    const csrfToken = document.querySelector('[name="csrfmiddlewaretoken"]').value;
    xhr.open('POST', button.dataset.operation);
    xhr.setRequestHeader('X-CSRFToken', csrfToken);
    xhr.setRequestHeader('Content-Type', 'application/json');
    xhr.responseType = 'json';

    xhr.onload = function () {
        const data = xhr.response;
        if (data === null) {
            showError('Ошибка сервера');
        } else if (xhr.status === 200) {
            answerBlock.classList.add('bg-success-subtle', 'text-success-emphasis');
            answerBlock.innerText = 'Ответ: ' + data.answer;
        } else {
            showError(data.error || 'Ошибка сервера');
        }
    };

    xhr.onerror = function () {
        showError('Ошибка соединения с сервером');
    };

    xhr.send(JSON.stringify(variables));
}

document.addEventListener("DOMContentLoaded", function () {
    const buttons = document.querySelectorAll('button');
    for (let i = 0; i < buttons.length; i++) {
        buttons[i].addEventListener("click", onClick);
    }
});
