document.addEventListener('DOMContentLoaded', function() {
    const stockInput = document.getElementById('stock-input');
    const amountInput = document.getElementById('amount-input');
    const addButton = document.getElementById('add-button');
    const portfolioItemsContainer = document.getElementById('portfolio-items');
    const stockCountEl = document.getElementById('stock-count');
    const totalInvestmentEl = document.getElementById('total-investment');

    let portfolio = JSON.parse(localStorage.getItem('userPortfolio')) || [];

    const renderPortfolio = () => {
        portfolioItemsContainer.innerHTML = ''; 
        let totalInvestment = 0;
        if (portfolio.length === 0) {
            portfolioItemsContainer.innerHTML = '<p class="empty-portfolio-msg">Portföyünüze henüz hisse bulunmuyor.</p>';
        } else {
            portfolio.forEach((stock, index) => {
                const item = document.createElement('div');
                item.classList.add('portfolio-item');
                item.innerHTML = `<span>${stock.ticker}</span> <span style="color: var(--accent-green);">${parseFloat(stock.amount).toLocaleString('tr-TR')} TL</span>`;
                const deleteButton = document.createElement('button');
                deleteButton.textContent = '×';
                deleteButton.classList.add('delete-btn');
                deleteButton.onclick = () => { removeStock(index); };
                item.appendChild(deleteButton);
                portfolioItemsContainer.appendChild(item);
                totalInvestment += parseFloat(stock.amount);
            });
        }
        stockCountEl.textContent = portfolio.length;
        totalInvestmentEl.textContent = `${totalInvestment.toLocaleString('tr-TR')} TL`;
    };

    const addStock = () => {
        const stockTicker = stockInput.value.trim().toUpperCase();
        const stockAmount = parseFloat(amountInput.value);
        if (!stockTicker || !stockAmount || stockAmount <= 0) {
            alert('Lütfen geçerli bir hisse kodu ve 0\'dan büyük bir yatırım miktarı girin.');
            return;
        }
        const existingStock = portfolio.find(stock => stock.ticker === stockTicker);
        if (existingStock) {
            alert('Bu hisse senedi zaten portföyünüzde mevcut.');
            return;
        }
        portfolio.push({ ticker: stockTicker, amount: stockAmount });
        updateLocalStorage();
        renderPortfolio();
        stockInput.value = '';
        amountInput.value = '';
        stockInput.focus();
    };

    const removeStock = (index) => {
        portfolio.splice(index, 1);
        updateLocalStorage();
        renderPortfolio();
    };

    const updateLocalStorage = () => {
        localStorage.setItem('userPortfolio', JSON.stringify(portfolio));
    };

    addButton.addEventListener('click', addStock);
    amountInput.addEventListener('keypress', (event) => { if (event.key === 'Enter') addStock(); });
    stockInput.addEventListener('keypress', (event) => { if (event.key === 'Enter') amountInput.focus(); });
    
    renderPortfolio();
});