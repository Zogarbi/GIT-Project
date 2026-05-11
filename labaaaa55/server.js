const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 3000;

// Простий in-memory кошик (для демонстрації). Можна зберегти в файл при потребі.
let cart = [];

// Допоміжна функція: читати файл (синхронно зручніше для простого проєкту)
function readJSON(file) {
  try {
    const raw = fs.readFileSync(file, 'utf8');
    return JSON.parse(raw);
  } catch (e) {
    return null;
  }
}

// Обробник тіла запиту (async)
function collectRequestData(req) {
  return new Promise((resolve, reject) => {
    let body = '';
    req.on('data', chunk => body += chunk);
    req.on('end', () => {
      try {
        const parsed = body ? JSON.parse(body) : {};
        resolve(parsed);
      } catch (e) {
        resolve({});
      }
    });
    req.on('error', err => reject(err));
  });
}

const server = http.createServer(async (req, res) => {
  // Маршрут: GET /products -> повернути список товарів з products.json
  if (req.method === 'GET' && req.url === '/products') {
    const products = readJSON(path.join(__dirname, 'products.json')) || [];
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify(products));
    return;
  }

  // GET /cart -> повернути поточний кошик
  if (req.method === 'GET' && req.url === '/cart') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify(cart));
    return;
  }

  // POST /cart -> додати товар до кошика (тіло: { id: <productId>, qty: 1 })
  if (req.method === 'POST' && req.url === '/cart') {
    const body = await collectRequestData(req);
    const products = readJSON(path.join(__dirname, 'products.json')) || [];
    const product = products.find(p => p.id === Number(body.id));
    if (!product) {
      res.writeHead(400, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ error: 'Product not found' }));
      return;
    }
    // просте додавання: якщо вже є — інкремент, інакше пуш
    const exist = cart.find(c => c.id === product.id);
    if (exist) {
      exist.qty = (exist.qty || 1) + (body.qty ? Number(body.qty) : 1);
    } else {
      cart.push({ id: product.id, name: product.name, price: product.price, qty: body.qty ? Number(body.qty) : 1 });
    }
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ success: true, cart }));
    return;
  }

  // POST /purchase -> оформити покупку (жорстко: очищає кошик та повертає підсумок)
  if (req.method === 'POST' && req.url === '/purchase') {
    const body = await collectRequestData(req); // можна використовувати дані: name, address, etc.
    // тут могла б бути валідація, збереження в БД тощо
    const total = cart.reduce((s, it) => s + it.price * (it.qty || 1), 0);
    const receipt = { purchased: cart.slice(), total, info: body };
    cart = []; // очищуємо кошик
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ success: true, receipt }));
    return;
  }

  // Статичні файли: index.html, css, js, картинки
  let filePath = '.' + (req.url === '/' ? '/index.html' : req.url);
  const ext = path.extname(filePath).toLowerCase();

  // Обмежена карта mime-типів
  const mime = {
    '.html': 'text/html; charset=utf-8',
    '.js': 'text/javascript; charset=utf-8',
    '.css': 'text/css; charset=utf-8',
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.svg': 'image/svg+xml',
    '.json': 'application/json; charset=utf-8'
  };

  const contentType = mime[ext] || 'application/octet-stream';

  fs.readFile(path.join(__dirname, filePath), (err, data) => {
    if (err) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('404 - Not Found');
    } else {
      res.writeHead(200, { 'Content-Type': contentType });
      res.end(data);
    }
  });
});

server.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});
