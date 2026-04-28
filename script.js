const orderForm = document.getElementById('orderForm');
const orderMessage = document.getElementById('orderMessage');
const whatsappOrderButton = document.getElementById('whatsappOrderButton');
const whatsappNumber = '911234567890';

function openWhatsAppOrder(orderData) {
  const message = `Hello Magnum Water Plant!%0A%0AName: ${encodeURIComponent(orderData.name)}%0APhone: ${encodeURIComponent(orderData.phone)}%0AAddress: ${encodeURIComponent(orderData.address)}%0AProduct: ${encodeURIComponent(orderData.product)}%0AQuantity: ${encodeURIComponent(orderData.quantity)}`;
  const url = `https://wa.me/${whatsappNumber}?text=${message}`;
  window.open(url, '_blank');
}

orderForm.addEventListener('submit', function (event) {
  event.preventDefault();

  const formData = new FormData(orderForm);
  const orderData = {
    name: formData.get('name'),
    phone: formData.get('phone'),
    address: formData.get('address'),
    product: formData.get('product'),
    quantity: formData.get('quantity'),
  };

  console.log('New Magnum order:', orderData);
  openWhatsAppOrder(orderData);

  orderMessage.textContent = 'Shukriya! Aapka order receive ho gaya hai. WhatsApp par bhi message bhej diya gaya hai.';
  orderForm.reset();
});

whatsappOrderButton.addEventListener('click', function () {
  const formData = new FormData(orderForm);
  const orderData = {
    name: formData.get('name') || 'N/A',
    phone: formData.get('phone') || 'N/A',
    address: formData.get('address') || 'N/A',
    product: formData.get('product') || 'N/A',
    quantity: formData.get('quantity') || '1',
  };

  openWhatsAppOrder(orderData);
});
