
document.addEventListener("DOMContentLoaded", function () {

    const apiURL = "/api/course/";

    const tableBody = document.getElementById("courseTableBody");
    const courseCount = document.getElementById("courseCount");
    const courseMessage = document.getElementById("courseMessage");
    const searchInput = document.getElementById("courseearch");
    const clearSearch = document.getElementById("clearSearch");

    let allcourse = [];

    // Escape API values before displaying them in HTML
    function escapeHTML(value) {
        return String(value ?? "").replace(/[&<>"']/g, function (char) {
            return {
                "&": "&amp;",
                "<": "&lt;",
                ">": "&gt;",
                '"': "&quot;",
                "'": "&#039;"
            }[char];
        });
    }

    // Get department information
    function getDepartment(course) {

        if (typeof course.department === "object" && course.department !== null) {
            return course.department.department_name || course.department.id || "";
        }

        return course.department ?? "";
    }

    // Fetch courses from REST API
    function loadcourse() {

        fetch(apiURL)
            .then(response => {
                if (!response.ok) {
                    throw new Error("Unable to load courses.");
                }
                return response.json();
            })
            .then(data => {
                allcourse = data;
                displaycourse(allcourse);
            })
            .catch(error => {
                tableBody.innerHTML = `
                    <tr>
                        <td colspan="7">
                            <div class="empty-state">
                                <h3>Unable to Load Courses</h3>
                                <p>${escapeHTML(error.message)}</p>
                            </div>
                        </td>
                    </tr>
                `;
            });
    }

    // Display courses in table
    function displaycourse(course) {

        courseCount.textContent = course.length;

        if (course.length === 0) {
            tableBody.innerHTML = `
                <tr>
                    <td colspan="7">
                        <div class="empty-state">
                            <div class="empty-icon">📚</div>
                            <h3>No Courses Found</h3>
                            <p>No course records match your search.</p>
                        </div>
                    </td>
                </tr>
            `;
            return;
        }

        tableBody.innerHTML = course.map((course, index) => {

            const department = getDepartment(course);

            return `
                <tr>
                    <td>${index + 1}</td>

                    <td>
                        <div class="department-name">
                            <strong>${escapeHTML(course.course_name)}</strong>
                        </div>
                    </td>

                    <td>
                        <span class="department-code">
                            ${escapeHTML(course.course_code)}
                        </span>
                    </td>

                    <td>${escapeHTML(department)}</td>

                    <td>
                        ${escapeHTML(course.duration_years)}
                        ${Number(course.duration_years) === 1 ? "Year" : "Years"}
                    </td>

                    <td>₹${escapeHTML(course.fees)}</td>

                    <td>
                        <div class="action-buttons">
                            <button
                                type="button"
                                class="delete-btn"
                                onclick="deleteCourse(${Number(course.id)})">
                                Delete
                            </button>
                        </div>
                    </td>
                </tr>
            `;

        }).join("");
    }

    // Delete course
    window.deleteCourse = function (id) {

        if (!confirm("Are you sure you want to delete this course?")) {
            return;
        }

        fetch(`${apiURL}${id}/`, {
            method: "DELETE",
            headers: {
                "X-CSRFToken": getCookie("csrftoken")
            }
        })
        .then(response => {
            if (!response.ok) {
                throw new Error("Unable to delete course.");
            }

            return response.json();
        })
        .then(data => {

            courseMessage.innerHTML = `
                <div class="form-message success">
                    ${escapeHTML(data.message || "Course deleted successfully!")}
                </div>
            `;

            loadcourse();
        })
        .catch(error => {
            courseMessage.innerHTML = `
                <div class="form-message error">
                    ${escapeHTML(error.message)}
                </div>
            `;
        });
    };

    // Get CSRF token
    function getCookie(name) {

        let cookieValue = null;

        if (document.cookie && document.cookie !== "") {

            const cookies = document.cookie.split(";");

            for (let cookie of cookies) {

                cookie = cookie.trim();

                if (cookie.startsWith(name + "=")) {
                    cookieValue = decodeURIComponent(
                        cookie.substring(name.length + 1)
                    );
                    break;
                }
            }
        }

        return cookieValue;
    }

    // Search course
    searchInput.addEventListener("input", function () {

        const searchValue = this.value.toLowerCase().trim();

        clearSearch.style.display = searchValue ? "inline-block" : "none";

        const filteredCourse = allcourse.filter(course => {

            const department = getDepartment(course);

            return (
                String(course.course_name).toLowerCase().includes(searchValue) ||
                String(course.course_code).toLowerCase().includes(searchValue) ||
                String(department).toLowerCase().includes(searchValue)
            );

        });

        displaycourse(filteredCourse);
    });

    // Clear search
    clearSearch.addEventListener("click", function () {

        searchInput.value = "";
        clearSearch.style.display = "none";

        displaycourse(allcourse);
    });

    // Initial API call
    loadcourse();

});
