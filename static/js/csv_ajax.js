$(document).ready(function() {
    console.log("CSV AJAX Script Loaded");
    
    // Get CSRF token from the DOM
    const csrftoken = $('[name=csrfmiddlewaretoken]').val();

    $("#csv-upload-form").submit(function(event) {
        event.preventDefault();

        const fileInput = $("#csv-file-input")[0].files;
        const loadingElement = $("#loading");
        const acknowledgeElement = $("#acknowledge");

        if (fileInput.length === 0) {
            acknowledgeElement.html(`
                <div class="alert alert-warning alert-dismissible fade show" role="alert">
                    <i class="bi bi-exclamation-triangle"></i> 
                    Please select a CSV file.
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            `);
            return;
        }

        const formData = new FormData();
        formData.append("csv_file", fileInput[0]);
        formData.append("csrfmiddlewaretoken", csrftoken);

        // Show loading spinner
        loadingElement.show();
        acknowledgeElement.html('');

        $.ajax({
            url: "/upload/",
            type: "POST",
            data: formData,
            processData: false,
            contentType: false,
            success: function(response) {
                loadingElement.hide();
                
                acknowledgeElement.html(`
                    <div class="alert alert-success alert-dismissible fade show" role="alert">
                        <i class="bi bi-check-circle"></i> 
                        <strong>Success!</strong> ${response.message} 
                        (${response.uploaded_count} records uploaded)
                        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                    </div>
                `);
                
                // Reset form
                $("#csv-upload-form")[0].reset();
                document.getElementById('file-name').textContent = '';
                
                // Redirect to data list after 2 seconds
                setTimeout(function() {
                    window.location.href = '/csv-list/';
                }, 2000);
            },
            error: function(xhr) {
                loadingElement.hide();
                
                let errorMessage = "An error occurred while uploading the file.";
                
                if (xhr.responseJSON && xhr.responseJSON.error) {
                    errorMessage = xhr.responseJSON.error;
                } else if (xhr.status === 400) {
                    errorMessage = "Please upload a valid CSV file.";
                } else if (xhr.status === 500) {
                    errorMessage = "Server error. Please try again later.";
                }
                
                acknowledgeElement.html(`
                    <div class="alert alert-danger alert-dismissible fade show" role="alert">
                        <i class="bi bi-exclamation-circle"></i> 
                        <strong>Error!</strong> ${errorMessage}
                        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                    </div>
                `);
            }
        });
    });
});
