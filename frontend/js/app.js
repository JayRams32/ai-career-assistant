
const API_BASE_URL = "https://careeros-api-fd93.onrender.com";

let resumeData = null;

const $ = id => document.getElementById(id);

function showMessage(id, message, type = "") {
    const element = $(id);
    if (!element) return;
    element.textContent = message;
    element.className = `message ${type}`;
}

function getErrorMessage(response) {
    return response.json().then(data => {
        if (typeof data.detail === "string") return data.detail;
        return JSON.stringify(data.detail || data);
    }).catch(() => `Request failed (${response.status})`);
}

function createSkillTags(skills, container) {
    container.replaceChildren();
    (skills || []).forEach(skill => {
        const tag = document.createElement("span");
        tag.className = "skill-tag";
        tag.textContent = skill;
        container.appendChild(tag);
    });
}

function renderSection(id, content) {
    const element = $(id);
    element.replaceChildren();

    if (!content || (Array.isArray(content) && !content.length)) {
        element.textContent = "No information detected.";
        return;
    }

    const values = Array.isArray(content) ? content : [content];

    values.forEach(item => {
        const p = document.createElement("p");
        p.textContent = typeof item === "string"
            ? item
            : JSON.stringify(item);
        element.appendChild(p);
    });
}

function setLoading(button, loading, text) {
    button.disabled = loading;
    button.textContent = loading ? text : button.dataset.originalText;
}

// Save button labels.
document.querySelectorAll(".primary-button").forEach(button => {
    button.dataset.originalText = button.textContent.trim();
});

// File selection and drag/drop.
const fileInput = $("resume-file");
const dropZone = $("drop-zone");

fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    $("file-name").textContent = file ? file.name : "No file selected";
});

["dragenter", "dragover"].forEach(event => {
    dropZone.addEventListener(event, e => {
        e.preventDefault();
        dropZone.classList.add("dragging");
    });
});

["dragleave", "drop"].forEach(event => {
    dropZone.addEventListener(event, e => {
        e.preventDefault();
        dropZone.classList.remove("dragging");
    });
});

dropZone.addEventListener("drop", e => {
    const file = e.dataTransfer.files[0];
    if (!file) return;

    const transfer = new DataTransfer();
    transfer.items.add(file);
    fileInput.files = transfer.files;
    $("file-name").textContent = file.name;
});

// Resume upload.
$("upload-button").addEventListener("click", async () => {
    const file = fileInput.files[0];

    if (!file) {
        showMessage("upload-message", "Please select a PDF resume.", "error");
        return;
    }

    if (file.type !== "application/pdf" && !file.name.toLowerCase().endsWith(".pdf")) {
        showMessage("upload-message", "Only PDF files are supported.", "error");
        return;
    }

    if (file.size > 5 * 1024 * 1024) {
        showMessage("upload-message", "File must be smaller than 5MB.", "error");
        return;
    }

    const button = $("upload-button");
    button.disabled = true;
    button.textContent = "Analysing resume...";

    try {
        const formData = new FormData();
        formData.append("file", file);

        const response = await fetch(`${API_BASE_URL}/resume/upload`, {
            method: "POST",
            body: formData
        });

        if (!response.ok) throw new Error(await getErrorMessage(response));

        resumeData = await response.json();

        const analysis = resumeData.analysis;
        $("resume-status").textContent = "Analysed";
        $("skills-count").textContent = analysis.technical_skills.length;

        createSkillTags(analysis.technical_skills, $("resume-skills"));

        const sections = analysis.sections || {};
        renderSection("education-content", sections.education);
        renderSection("experience-content", sections.experience);
        renderSection("projects-content", sections.projects);
        renderSection("certifications-content", sections.certifications);

        $("resume-results").hidden = false;
        showMessage("upload-message", "Resume analysed successfully!", "success");

    } catch (error) {
        showMessage("upload-message", error.message, "error");
    } finally {
        button.disabled = false;
        button.textContent = button.dataset.originalText;
    }
});

// Job matching.
$("analyse-job-button").addEventListener("click", async () => {
    if (!resumeData) {
        showMessage("job-message", "Upload your resume first.", "error");
        return;
    }

    const jobDescription = $("job-description").value.trim();

    if (!jobDescription) {
        showMessage("job-message", "Enter a job description.", "error");
        return;
    }

    const button = $("analyse-job-button");
    button.disabled = true;
    button.textContent = "Calculating match...";

    try {
        const response = await fetch(`${API_BASE_URL}/jobs/analyze`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                resume_skills: resumeData.analysis.technical_skills,
                job_description: jobDescription
            })
        });

        if (!response.ok) throw new Error(await getErrorMessage(response));

        const result = await response.json();

        $("empty-results").hidden = true;
        $("analysis-results").hidden = false;

        const score = Number(result.match_percentage || 0);
        $("match-percentage").textContent = `${score.toFixed(2)}%`;
        $("match-ring-value").textContent = `${score.toFixed(0)}%`;
        $("match-stat").textContent = `${score.toFixed(0)}%`;
        $("match-summary").textContent =
            `${result.matching_skills.length} skills matched out of ${
                result.required_skills.length + result.preferred_skills.length
            } identified requirements.`;

        createSkillTags(result.matching_skills, $("matching-skills"));
        createSkillTags(result.missing_skills, $("missing-skills"));
        createSkillTags(result.required_missing_skills, $("required-missing-skills"));
        createSkillTags(result.preferred_missing_skills, $("preferred-missing-skills"));

        const recommendations = $("recommendations-list");
        recommendations.replaceChildren();

        (result.recommendations || []).forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            recommendations.appendChild(li);
        });

        showMessage("job-message", "Job analysis completed!", "success");

    } catch (error) {
        showMessage("job-message", error.message, "error");
    } finally {
        button.disabled = false;
        button.textContent = button.dataset.originalText;
    }
});

// Interview preparation.
$("generate-interview-button").addEventListener("click", async () => {
    if (!resumeData) {
        showMessage("interview-message", "Upload your resume first.", "error");
        return;
    }

    const jobDescription = $("job-description").value.trim();

    if (!jobDescription) {
        showMessage("interview-message", "Enter a job description first.", "error");
        return;
    }

    const button = $("generate-interview-button");
    button.disabled = true;
    button.textContent = "Generating questions...";

    try {
        const response = await fetch(`${API_BASE_URL}/interview/generate`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                resume_skills: resumeData.analysis.technical_skills,
                job_description: jobDescription,
                resume_text: resumeData.extracted_text
            })
        });

        if (!response.ok) throw new Error(await getErrorMessage(response));

        const result = await response.json();
        const container = $("interview-questions");
        container.replaceChildren();

        result.questions.forEach((item, index) => {
            const card = document.createElement("article");
            card.className = "question-card";

            const category = document.createElement("span");
            category.className = "question-category";
            category.textContent = item.category;

            const heading = document.createElement("h4");
            heading.textContent = `QUESTION ${String(index + 1).padStart(2, "0")}`;

            const question = document.createElement("p");
            question.className = "question-text";
            question.textContent = item.question;

            const focus = document.createElement("p");
            focus.className = "question-focus";
            focus.textContent = `Focus: ${item.focus}`;

            const tip = document.createElement("p");
            tip.className = "question-tip";
            tip.textContent = `Preparation tip: ${item.answer_tip}`;

            card.append(category, heading, question, focus, tip);
            container.appendChild(card);
        });

        $("interview-count").textContent = `${result.total_questions} questions generated`;
        $("preparation-advice").textContent = result.preparation_advice;
        $("interview-results").hidden = false;

        showMessage("interview-message", "Interview questions generated!", "success");

    } catch (error) {
        showMessage("interview-message", error.message, "error");
    } finally {
        button.disabled = false;
        button.textContent = button.dataset.originalText;
    }
});

// LinkedIn optimiser.
$("optimise-linkedin-button").addEventListener("click", async () => {
    const profileText = $("linkedin-profile").value.trim();

    if (!profileText) {
        showMessage("linkedin-message", "Paste your LinkedIn profile first.", "error");
        return;
    }

    const button = $("optimise-linkedin-button");
    button.disabled = true;
    button.textContent = "Optimising profile...";

    try {
        const response = await fetch(`${API_BASE_URL}/linkedin/optimise`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ profile_text: profileText })
        });

        if (!response.ok) throw new Error(await getErrorMessage(response));

        const result = await response.json();

        $("linkedin-headline").textContent = result.headline;
        $("linkedin-about").textContent = result.about;

        createSkillTags(result.detected_skills, $("linkedin-skills"));

        const list = $("linkedin-recommendations");
        list.replaceChildren();

        result.recommendations.forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            list.appendChild(li);
        });

        $("linkedin-results").hidden = false;
        showMessage("linkedin-message", "LinkedIn profile analysed successfully!", "success");

    } catch (error) {
        showMessage("linkedin-message", error.message, "error");
    } finally {
        button.disabled = false;
        button.textContent = button.dataset.originalText;
    }
});

// Copy generated LinkedIn text.
document.querySelectorAll(".copy-button").forEach(button => {
    button.addEventListener("click", async () => {
        const text = $(button.dataset.copy).textContent;

        try {
            await navigator.clipboard.writeText(text);
            button.textContent = "Copied!";
            setTimeout(() => button.textContent = "Copy text", 1800);
        } catch {
            button.textContent = "Copy unavailable";
        }
    });
});

// Backend health indicator.
async function checkBackend() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (!response.ok) throw new Error("Offline");
    } catch {
        document.querySelector(".top-right").innerHTML =
            '<span style="color:#ff9859">● Backend unavailable</span><div class="avatar">C</div>';
    }
}

checkBackend();
