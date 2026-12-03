// ============================================================
// ELEMENTS
// ============================================================

const form =
    document.getElementById(
        "predictionForm"
    );

const loading =
    document.getElementById(
        "loading"
    );

const results =
    document.getElementById(
        "results"
    );


// ============================================================
// DROPDOWN FIELDS
// ============================================================

const dropdownFields = [

    "Gender",

    "Country",

    "Ethnicity",

    "Family_History",

    "Radiation_Exposure",

    "Iodine_Deficiency",

    "Smoking",

    "Obesity",

    "Diabetes"

];


// ============================================================
// LOAD OPTIONS FROM FASTAPI
// ============================================================

async function loadOptions() {

    try {

        const response =
            await fetch("/options");

        const options =
            await response.json();


        dropdownFields.forEach(
            fieldName => {

                const select =
                    document.getElementById(
                        fieldName
                    );


                const values =
                    options[fieldName];


                values.forEach(
                    value => {

                        const option =
                            document.createElement(
                                "option"
                            );

                        option.value =
                            value;

                        option.textContent =
                            value;

                        select.appendChild(
                            option
                        );

                    }

                );

            }
        );

    }

    catch (error) {

        console.error(
            "Unable to load encoder options:",
            error
        );

        alert(
            "Unable to load dropdown values. " +
            "Please check FastAPI."
        );

    }

}


// ============================================================
// LOAD OPTIONS WHEN PAGE OPENS
// ============================================================

document.addEventListener(
    "DOMContentLoaded",
    loadOptions
);


// ============================================================
// FORM SUBMISSION
// ============================================================

form.addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();


        // Show loading

        loading.classList.remove(
            "hidden"
        );

        results.classList.add(
            "hidden"
        );


        // ====================================================
        // COLLECT USER DATA
        // ====================================================

        const data = {

            Age:
                document.getElementById(
                    "Age"
                ).value,

            Gender:
                document.getElementById(
                    "Gender"
                ).value,

            Country:
                document.getElementById(
                    "Country"
                ).value,

            Ethnicity:
                document.getElementById(
                    "Ethnicity"
                ).value,

            Family_History:
                document.getElementById(
                    "Family_History"
                ).value,

            Radiation_Exposure:
                document.getElementById(
                    "Radiation_Exposure"
                ).value,

            Iodine_Deficiency:
                document.getElementById(
                    "Iodine_Deficiency"
                ).value,

            Smoking:
                document.getElementById(
                    "Smoking"
                ).value,

            Obesity:
                document.getElementById(
                    "Obesity"
                ).value,

            Diabetes:
                document.getElementById(
                    "Diabetes"
                ).value,

            TSH_Level:
                document.getElementById(
                    "TSH_Level"
                ).value,

            T3_Level:
                document.getElementById(
                    "T3_Level"
                ).value,

            T4_Level:
                document.getElementById(
                    "T4_Level"
                ).value,

            Nodule_Size:
                document.getElementById(
                    "Nodule_Size"
                ).value

        };


        try {

            // ==================================================
            // SEND DATA TO FASTAPI
            // ==================================================

            const response =
                await fetch(
                    "/predict",
                    {

                        method: "POST",

                        headers: {

                            "Content-Type":
                                "application/json"

                        },

                        body:
                            JSON.stringify(data)

                    }
                );


            const result =
                await response.json();


            // Hide loading

            loading.classList.add(
                "hidden"
            );


            // ==================================================
            // CHECK ERROR
            // ==================================================

            if (!result.success) {

                alert(
                    "Prediction Error:\n\n" +
                    result.error
                );

                return;

            }


            // ==================================================
            // DISPLAY RESULT
            // ==================================================

            displayResults(
                result
            );

        }

        catch (error) {

            loading.classList.add(
                "hidden"
            );

            console.error(
                error
            );

            alert(
                "Unable to connect to FastAPI server."
            );

        }

    }
);


// ============================================================
// DISPLAY RESULTS
// ============================================================

function displayResults(result) {


    results.classList.remove(
        "hidden"
    );


    // ========================================================
    // FINAL RESULT
    // ========================================================

    const finalPrediction =
        document.getElementById(
            "finalPrediction"
        );


    finalPrediction.textContent =
        result.final_prediction.toUpperCase();


    // ========================================================
    // VOTE TEXT
    // ========================================================

    document.getElementById(
        "voteText"
    ).textContent =

        `${result.majority_votes} out of 5 models agree`;


    // ========================================================
    // EXPLANATION
    // ========================================================

    document.getElementById(
        "explanationText"
    ).textContent =
        result.explanation;


    // ========================================================
    // MODEL CARDS
    // ========================================================

    const modelResults =
        document.getElementById(
            "modelResults"
        );


    modelResults.innerHTML = "";


    const icons = {

        "Logistic Regression":
            "◉",

        "Decision Tree":
            "◇",

        "Random Forest":
            "♢",

        "Support Vector Machine":
            "△",

        "K-Nearest Neighbors":
            "○"

    };


    Object.entries(
        result.predictions
    ).forEach(
        ([model, prediction]) => {


            const card =
                document.createElement(
                    "div"
                );


            card.className =
                "model-card";


            card.innerHTML = `

                <div class="model-icon">
                    ${icons[model] || "◆"}
                </div>

                <div class="model-name">
                    ${model}
                </div>

                <div class="model-prediction">
                    ${prediction.toUpperCase()}
                </div>

            `;


            modelResults.appendChild(
                card
            );

        }
    );


    // ========================================================
    // VOTE BARS
    // ========================================================

    const voteBars =
        document.getElementById(
            "voteBars"
        );


    voteBars.innerHTML = "";


    Object.entries(
        result.vote_count
    ).forEach(
        ([prediction, count]) => {


            const percentage =
                (count / 5) * 100;


            const row =
                document.createElement(
                    "div"
                );


            row.className =
                "vote-row";


            row.innerHTML = `

                <div class="vote-info">

                    <span>
                        ${prediction.toUpperCase()}
                    </span>

                    <span>
                        ${count} / 5 votes
                    </span>

                </div>

                <div class="vote-track">

                    <div
                        class="vote-fill"
                        style="width: ${percentage}%">
                    </div>

                </div>

            `;


            voteBars.appendChild(
                row
            );

        }
    );


    // ========================================================
    // SCROLL TO RESULT
    // ========================================================

    results.scrollIntoView({
        behavior: "smooth"
    });

}


// ============================================================
// RESET
// ============================================================

function resetPrediction() {

    form.reset();

    results.classList.add(
        "hidden"
    );

    window.scrollTo({

        top: 0,

        behavior: "smooth"

    });

}