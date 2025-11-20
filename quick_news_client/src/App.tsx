import { useState } from 'react';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import ArticleGrid from './components/ArticleGrid';
import RightPanel from './components/RightPanel';
import SmartSearch from './components/smartSearch';

function App() {
  const [selectedCategory, setSelectedCategory] = useState('Home');
  const[searchTerm,setSearchTerm] = useState('');
  const [showSmartSearch, setSmartSearch] = useState(false);


  return (
    <div className="min-h-screen bg-gray-50 flex">
      <Sidebar
        selectedCategory={selectedCategory}
        onSelectCategory={setSelectedCategory}
      />

      <div className="flex-1 flex flex-col">
        <Header onOpenAI={() => setSmartSearch(true)} searchTerm={searchTerm} setSearchTerm={setSearchTerm} />

        <main className="flex-1 p-6">
          

          <ArticleGrid searchTerm={searchTerm} setSearchTerm={setSearchTerm}/>
        </main>
      </div>

      <RightPanel />
      {showSmartSearch && <SmartSearch onClose={() => setSmartSearch(false)} />}

    </div>
  );
}

export default App;
