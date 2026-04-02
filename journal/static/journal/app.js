"use strict";
const endpointMap = {
    students: '/api/students/',
    'attendance-matrix': '/api/attendance-matrix/',
    'grades-matrix': '/api/grades-matrix/',
};
const containerMap = {
    students: 'students-container',
    'attendance-matrix': 'attendance-matrix-container',
    'grades-matrix': 'grades-matrix-container',
};
function getGroupFilterValue(resource) {
    const mapping = {
        students: 'group-filter',
        'attendance-matrix': 'dashboard-group-filter',
        'grades-matrix': 'grades-group-filter',
    };
    const elementId = mapping[resource];
    const select = document.getElementById(elementId);
    return (select === null || select === void 0 ? void 0 : select.value) ?? '';
}
function renderSimpleTable(items) {
    if (!items.length) {
        return '<p>Данные отсутствуют.</p>';
    }
    const headers = Object.keys(items[0]);
    const headHtml = headers.map((header) => `<th>${header}</th>`).join('');
    const bodyHtml = items
        .map((item) => {
        const columns = headers.map((header) => `<td>${item[header] ?? ''}</td>`).join('');
        return `<tr>${columns}</tr>`;
    })
        .join('');
    return `
    <div class="table-wrapper">
      <table class="table">
        <thead><tr>${headHtml}</tr></thead>
        <tbody>${bodyHtml}</tbody>
      </table>
    </div>
  `;
}
function renderMatrixTable(data) {
    if (!data.rows.length || !data.headers.length) {
        return '<p>Данные отсутствуют.</p>';
    }
    const headersHtml = data.headers
        .map((header) => `<th title="${header.topic}">${header.label}</th>`)
        .join('');
    const rowsHtml = data.rows
        .map((row) => {
        const cellsHtml = row.cells
            .map((cell) => `<td class="matrix-cell" title="${cell.title}">${cell.value}</td>`)
            .join('');
        return `
        <tr>
          <td class="sticky-col student-col">${row.student}</td>
          <td class="sticky-col group-col">${row.group}</td>
          ${cellsHtml}
        </tr>
      `;
    })
        .join('');
    return `
    <div class="table-wrapper">
      <table class="table matrix-table">
        <thead>
          <tr>
            <th class="sticky-col student-col">Студент</th>
            <th class="sticky-col group-col">Группа</th>
            ${headersHtml}
          </tr>
        </thead>
        <tbody>
          ${rowsHtml}
        </tbody>
      </table>
    </div>
  `;
}
async function loadResource(resource) {
    const endpoint = endpointMap[resource];
    const containerId = containerMap[resource];
    const container = document.getElementById(containerId);
    if (!endpoint || !container) {
        return;
    }
    let url = endpoint;
    const groupValue = getGroupFilterValue(resource);
    if (groupValue) {
        url += `?group=${encodeURIComponent(groupValue)}`;
    }
    container.innerHTML = '<p>Загрузка...</p>';
    const response = await fetch(url, {
        headers: {
            'X-Requested-With': 'XMLHttpRequest',
        },
    });
    const data = await response.json();
    if (resource === 'students') {
        container.innerHTML = renderSimpleTable(data.items);
    }
    else {
        container.innerHTML = renderMatrixTable(data);
    }
}
function bindButtons() {
    document.querySelectorAll('[data-load]').forEach((button) => {
        button.addEventListener('click', () => {
            const resource = button.dataset.load;
            if (resource) {
                void loadResource(resource);
            }
        });
    });
}
document.addEventListener('DOMContentLoaded', () => {
    bindButtons();
    if (document.getElementById('attendance-matrix-container')) {
        void loadResource('attendance-matrix');
    }
    if (document.getElementById('students-container')) {
        void loadResource('students');
    }
    if (document.getElementById('grades-matrix-container')) {
        void loadResource('grades-matrix');
    }
});