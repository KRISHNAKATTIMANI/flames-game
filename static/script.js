const form = document.getElementById('flamesForm');
const resEl = document.getElementById('result');

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const name1 = document.getElementById('name1').value;
  const name2 = document.getElementById('name2').value;

  resEl.textContent = 'Calculating...';

  try {
    const resp = await fetch('/api/flames', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name1, name2 })
    });

    const data = await resp.json();

    if (!resp.ok) throw new Error(data.message || 'Something went wrong');

    resEl.innerHTML = `
      <p class="tag">Remaining letter count: ${data.count}</p>
      <h2>${data.relation}</h2>
      <p class="sub">("${data.letter}" from FLAMES)</p>
    `;
  } catch (err) {
    resEl.innerHTML = `<p style="color: var(--error);">${err.message}</p>`;
  }
});
