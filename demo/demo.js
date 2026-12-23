'use strict';

const surface = document.querySelector('main');
const palette = document.querySelector('#palette');
const form = document.querySelector('form');
const field = form.querySelector('input');
const list = document.querySelector('ul');

function applyTheme() {
  const level = document.querySelector('[name=level]:checked').value;
  surface.dataset.level = level;
  palette.disabled = level === '0';
  if (palette.disabled) delete surface.dataset.slop;
  else surface.dataset.slop = palette.value;
}

function updateProgress() {
  const total = list.children.length;
  const done = list.querySelectorAll(':checked').length;
  document.querySelector('output').textContent = done + ' of ' + total + ' done';
  document.querySelector('.slop-meter').style.width = (total ? done / total * 100 : 0) + '%';
}

function addTask(text, done = false) {
  const row = document.createElement('li');
  row.className = 'slop-panel';
  const label = document.createElement('label');
  const box = document.createElement('input');
  box.type = 'checkbox';
  box.checked = done;
  const name = document.createElement('span');
  name.textContent = text;
  label.append(box, name);
  const remove = document.createElement('button');
  remove.type = 'button';
  remove.setAttribute('aria-label', 'Remove ' + text);
  remove.textContent = '×';
  remove.addEventListener('click', () => {
    const neighbor = row.nextElementSibling || row.previousElementSibling;
    row.remove();
    updateProgress();
    (neighbor?.querySelector('button') || field).focus();
  });
  row.append(label, remove);
  list.append(row);
  updateProgress();
}

document.querySelector('header').addEventListener('change', applyTheme);
list.addEventListener('change', updateProgress);
form.addEventListener('submit', event => {
  event.preventDefault();
  if (field.value.trim()) addTask(field.value.trim());
  form.reset();
  field.focus();
});

addTask('Finish the logo', true);
addTask('Check the mobile layout');
addTask('Publish on GitHub');
applyTheme();
