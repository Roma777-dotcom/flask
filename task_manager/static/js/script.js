
document.addEventListener('DOMContentLoaded', function () {

    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });


    const deleteButtons = document.querySelectorAll('.btn-outline-danger');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function (e) {
            if (!confirm('Вы уверены, что хотите удалить эту задачу?')) {
                e.preventDefault();
            }
        });
    });


    const taskForm = document.querySelector('form');
    if (taskForm) {
        taskForm.addEventListener('submit', function (e) {
            const title = document.getElementById('title');
            if (title.value.trim() === '') {
                e.preventDefault();
                title.classList.add('is-invalid');
                alert('Пожалуйста, введите заголовок задачи');
            }
        });
    }


    const requiredFields = document.querySelectorAll('[required]');
    requiredFields.forEach(field => {
        field.addEventListener('input', function () {
            if (this.value.trim() !== '') {
                this.classList.remove('is-invalid');
            }
        });
    });
});