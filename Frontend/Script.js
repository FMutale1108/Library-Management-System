// Fetch available books
if (document.getElementById('book-list')) {
    fetch('http://localhost:5000/books')
      .then(res => res.json())
      .then(data => {
        const list = document.getElementById('book-list');
        list.innerHTML = '';
        data.forEach(book => {
          const item = document.createElement('div');
          item.textContent = `${book.title} by ${book.author}`;
          list.appendChild(item);
        });
      });
  }
  
  // Fetch borrowed books (placeholder logic)
  if (document.getElementById('borrowed-list')) {
    // You can replace this with your backend call
    const borrowedList = document.getElementById('borrowed-list');
    borrowedList.innerHTML = '<div>No books borrowed yet.</div>';
  }