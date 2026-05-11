let currentProduct = null;

// Відкрити модалку
function openModal(name, img, desc, price, id) {
  currentProduct = { id, name, img, desc, price };
  document.getElementById('modal-title').textContent = name;
  document.getElementById('modal-img').src = img;
  document.getElementById('modal-desc').textContent = desc;
  document.getElementById('modal-price').textContent = price;
  document.getElementById('product-modal').style.display = 'flex';
  document.body.style.overflow = 'hidden';
}

function closeModal() {
  document.getElementById('product-modal').style.display = 'none';
  document.body.style.overflow = 'auto';
  currentProduct = null;
}

// Оновлення лічильника кошика
async function updateCartCounter() {
  try {
    const res = await fetch('/cart');
    const cart = await res.json();
    const totalItems = cart.reduce((s, it) => s + (it.qty || 1), 0);
    document.getElementById('cart-link').innerHTML =
      `<i class="fas fa-shopping-cart"></i> Кошик (${totalItems})`;
  } catch (e) {
    console.error('Could not update cart counter', e);
  }
}

// Додаємо товар у кошик
async function addToCart() {
  if (!currentProduct) return;
  try {
    const res = await fetch('/cart', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ id: currentProduct.id, qty: 1 })
    });
    const data = await res.json();
    if (data.success) {
      alert(`"${currentProduct.name}" додано в кошик`);
      updateCartCounter();
      closeModal();
    }
  } catch (e) {
    alert('Мережева помилка при додаванні в кошик');
  }
}

// Купити товар
async function buyProduct() {
  if (!currentProduct) return;
  const ok = confirm(`Підтвердити покупку ${currentProduct.name} за ${currentProduct.price} грн?`);
  if (!ok) return;

  try {
    await fetch('/cart', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ id: currentProduct.id, qty: 1 })
    });

    const res = await fetch('/purchase', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: "Клієнт" })
    });

    const data = await res.json();
    if (data.success) {
      alert(`Покупка оформлена! Сума: ${data.receipt.total} грн`);
      updateCartCounter();
      closeModal();
    }
  } catch (e) {
    alert('Помилка при оформленні покупки');
  }
}

// Завантажуємо товари з сервера
async function loadProducts() {
  try {
    const res = await fetch('/products');
    const products = await res.json();

    const catalog = document.getElementById('catalog');
    catalog.innerHTML = '';

    products.forEach(p => {
      const div = document.createElement('div');
      div.className = 'product';

      div.innerHTML = `
        <div class="circle-image">
          <img src="${p.img}" alt="${p.name}">
        </div>
        <h3>${p.name}</h3>
        <p class="price">${p.price} ₴</p>
      `;

      div.addEventListener('click', () => openModal(p.name, p.img, p.desc, p.price, p.id));

      catalog.appendChild(div);
    });

  } catch (e) {
    console.error('Не вдалося завантажити товари', e);
  }
}

// Ініціалізація
window.addEventListener('load', () => {
  loadProducts();
  updateCartCounter();
});

// Закриття модалки при кліку на фон
document.getElementById('product-modal').addEventListener('click', (e) => {
  if (e.target === document.getElementById('product-modal')) closeModal();
});

// Escape закриває вікно
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeModal();
});
