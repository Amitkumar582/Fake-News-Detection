document.getElementById('btn').addEventListener('click', async () => {
  const title = document.getElementById('title').value.trim();
  const text = document.getElementById('text').value.trim();
  if (!title && !text) { alert('Please enter title or article text.'); return; }
  const out = document.getElementById('result'); out.classList.remove('hidden');
  document.getElementById('badge').textContent = 'Analyzing...';
  try {
    const res = await fetch('/predict', {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({title, text})
    });
    const j = await res.json();
    if (!j.success) { document.getElementById('badge').textContent='Error'; alert(j.error||'Prediction failed'); return; }
    document.getElementById('badge').textContent = j.label;
    document.getElementById('label').textContent = j.label;
    document.getElementById('score').textContent = j.score;
    document.getElementById('prob').textContent = (j.probability_fake*100).toFixed(1)+'%';
    const badge = document.getElementById('badge');
    if (j.label==='FAKE') { badge.style.background='linear-gradient(90deg,#ffedd5,#fee2e2)'; badge.style.color='#991b1b'; }
    else { badge.style.background='linear-gradient(90deg,#ecfdf5,#d1fae5)'; badge.style.color='#065f46'; }
  } catch(e){ document.getElementById('badge').textContent='Error'; alert('Network error: '+e.message); }
});
document.getElementById('clear').addEventListener('click', () => {
  document.getElementById('title').value=''; document.getElementById('text').value=''; document.getElementById('result').classList.add('hidden');
});