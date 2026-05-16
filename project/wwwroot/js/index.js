document.addEventListener('DOMContentLoaded', () => {
    
    document.getElementById('add-email-btn').addEventListener('click', function() {
        var container = document.getElementById('formset-container');

        var allInputs = container.querySelectorAll('input');
        var lastInput = allInputs[allInputs.length - 1];

        if (lastInput) {
            if (lastInput.value.trim() === '' || !lastInput.checkValidity()) {
                lastInput.focus();
                return;
            }
        }

        var totalFormsInput = document.getElementById('id_form-TOTAL_FORMS');
        var currentFormCount = parseInt(totalFormsInput.value);

        var firstForm = container.getElementsByClassName('email-form-row')[0];
        var newForm = firstForm.cloneNode(true);

        var inputs = newForm.querySelectorAll('input');
        
        inputs.forEach(function(input) {
            var name = input.getAttribute('name');
            if (name) {
                input.setAttribute('name', name.replace('-0-', '-' + currentFormCount + '-'));
                input.setAttribute('id', input.getAttribute('id').replace('-0-', '-' + currentFormCount + '-'));
                input.value = ''; 
                
                input.classList.remove('valid', 'invalid');
            }
        });
        
        container.appendChild(newForm);
        totalFormsInput.value = currentFormCount + 1;
    });

});