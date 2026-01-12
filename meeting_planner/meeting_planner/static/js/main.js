
document.addEventListener('DOMContentLoaded', function() {
    validateBookingForm();
    
    setupTimeSlotValidation();
    
    initializeBootstrapComponents();
});

function validateBookingForm() {
    const form = document.getElementById('bookingForm');
    if (!form) return;

    form.addEventListener('submit', function(e) {
        const startTime = document.querySelector('input[name="start_time"]').value;
        const endTime = document.querySelector('input[name="end_time"]').value;
        const date = document.querySelector('input[name="date"]').value;

        if (startTime && endTime) {
            const start = new Date(`2000-01-01 ${startTime}`);
            const end = new Date(`2000-01-01 ${endTime}`);

            if (end <= start) {
                e.preventDefault();
                showAlert('danger', 'End time must be after start time');
                return false;
            }
        }

        if (date) {
            const selectedDate = new Date(date);
            const today = new Date();
            today.setHours(0, 0, 0, 0);

            if (selectedDate < today) {
                e.preventDefault();
                showAlert('danger', 'Cannot book a room for a past date');
                return false;
            }
        }

        return true;
    });
}

function setupTimeSlotValidation() {
    const startTimeInput = document.querySelector('input[name="start_time"]');
    const endTimeInput = document.querySelector('input[name="end_time"]');

    if (!startTimeInput || !endTimeInput) return;

    [startTimeInput, endTimeInput].forEach(input => {
        input.addEventListener('change', function() {
            const startTime = startTimeInput.value;
            const endTime = endTimeInput.value;

            if (startTime && endTime) {
                const start = new Date(`2000-01-01 ${startTime}`);
                const end = new Date(`2000-01-01 ${endTime}`);

                if (end <= start) {
                    endTimeInput.classList.add('is-invalid');
                    showAlert('danger', 'End time must be after start time');
                } else {
                    endTimeInput.classList.remove('is-invalid');
                }
            }
        });
    });
}

function showAlert(type, message) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.setAttribute('role', 'alert');
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }
}

function initializeBootstrapComponents() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

function formatTime(timeString) {
    const [hours, minutes] = timeString.split(':');
    return `${hours}:${minutes}`;
}

function checkTimeConflict(roomId, date, startTime, endTime) {
    const xhr = new XMLHttpRequest();
    xhr.open('GET', `/api/check-conflict/?room=${roomId}&date=${date}&start=${startTime}&end=${endTime}`);
    xhr.onload = function() {
        if (xhr.status === 200) {
            const response = JSON.parse(xhr.responseText);
            if (response.conflict) {
                showAlert('danger', `Conflict: Room is booked from ${response.conflicting_start} to ${response.conflicting_end}`);
            }
        }
    };
    xhr.send();
}

function smoothScroll(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

function confirmDelete(itemName) {
    return confirm(`Are you sure you want to delete ${itemName}? This action cannot be undone.`);
}

function toggleEquipment(element) {
    element.classList.toggle('selected');
    const checkbox = element.querySelector('input[type="checkbox"]');
    if (checkbox) {
        checkbox.checked = !checkbox.checked;
    }
}

function navigateMonth(direction) {
    const form = document.querySelector('[data-calendar-form]');
    if (form) {
        const currentDate = new Date(document.querySelector('input[name="date"]').value);
        const newDate = new Date(currentDate);
        newDate.setMonth(newDate.getMonth() + direction);
        
    }
}

document.addEventListener('keydown', function(event) {
    if (event.altKey && event.key === 'b') {
        const bookingBtn = document.querySelector('a[href*="create_booking"]');
        if (bookingBtn) bookingBtn.click();
    }
    
    if (event.altKey && event.key === 'r') {
        const roomBtn = document.querySelector('a[href*="room_list"]');
        if (roomBtn) roomBtn.click();
    }
});

function initializeDatePicker() {
    const dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(input => {
        const today = new Date().toISOString().split('T')[0];
        input.setAttribute('min', today);
    });
}

initializeDatePicker();

function enableFormAutoSave(formId) {
    const form = document.getElementById(formId);
    if (!form) return;

    form.addEventListener('change', function() {
        const formData = new FormData(form);
        const data = Object.fromEntries(formData);
        localStorage.setItem(`form-${formId}`, JSON.stringify(data));
    });

    const savedData = localStorage.getItem(`form-${formId}`);
    if (savedData) {
        const data = JSON.parse(savedData);
        Object.keys(data).forEach(key => {
            const field = form.querySelector(`[name="${key}"]`);
            if (field) {
                field.value = data[key];
            }
        });
    }
}

function addNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} position-fixed bottom-0 end-0 m-3`;
    notification.setAttribute('role', 'alert');
    notification.style.zIndex = '9999';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.body.appendChild(notification);

    setTimeout(() => {
        notification.remove();
    }, 4000);
}
