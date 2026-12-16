
document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("search");
    const searchForm = document.getElementById("searchForm");
    const clearButton = document.getElementById("clearSearch");

    // Stop if this page does not contain the search form
    if (!searchInput || !searchForm || !clearButton) {
        return;
    }

    let searchTimer;

    searchInput.addEventListener("input", function () {

        clearTimeout(searchTimer);

        clearButton.style.display = this.value.trim()
            ? "inline-block"
            : "none";

        searchTimer = setTimeout(function () {
            searchForm.submit();
        }, 500);

    });

    clearButton.addEventListener("click", function () {
        searchInput.value = "";
        searchForm.submit();
    });

});
