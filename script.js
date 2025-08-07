fetch('apis.json')
  .then(res => res.json())
  .then(apis => {
    const container = document.getElementById('api-list');
    apis.forEach(api => {
      const card = document.createElement('div');
      card.className = 'api-card';

      card.innerHTML = `
        <h2>${api.name}</h2>
        <p>${api.description}</p>
        <a href="apis/${api.folder}/${api.entry}" target="_blank">🔗 Open API</a>
      `;

      container.appendChild(card);
    });
  })
  .catch(err => {
    console.error("Error loading APIs:", err);
  });
