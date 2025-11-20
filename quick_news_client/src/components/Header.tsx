import { Search, Moon, Sparkles, User } from 'lucide-react';
interface HeaderProps {
  searchTerm: any;
  setSearchTerm: (fn: any) => void;
  onOpenAI: () => void;
}

function Header({onOpenAI,searchTerm, setSearchTerm}:HeaderProps) {
  return (
    <header className="bg-white border-b border-gray-200 px-6 py-4 sticky top-0 z-10">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <div className="w-10 h-10 bg-blue-600 rounded-lg flex items-center justify-center">
            <span className="text-white font-bold">SD</span>
          </div>
          <h2 className="font-bold text-xl text-gray-900">Smart News Digest</h2>
        </div>

        <div className="flex-1 max-w-2xl mx-8 flex gap-2">
          <div className="relative flex-1">
            <input
              id="searchBar"
              type="text"
              placeholder="Search articles..."
              className="w-full pl-4 pr-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>
          <button onClick={()=>{
            let searchBarContent: string = (document.getElementById("searchBar") as HTMLInputElement | null)?.value ?? '';
            if(searchBarContent !== '' || searchTerm == ''){
              setSearchTerm(searchBarContent);
            }
          }} className="px-6 py-2 bg-blue-600 text-white font-medium rounded-lg hover:bg-blue-700 transition-colors flex items-center gap-2">
            <Search className="w-5 h-5" />
            Search
          </button>
        </div>

        <div className="flex items-center gap-3">

          <button
            onClick={onOpenAI}
            className="px-4 py-2 bg-gradient-to-r from-purple-500 to-blue-600 text-white font-medium rounded-lg hover:shadow-lg transition-shadow flex items-center gap-2"
          >
            <Sparkles className="w-5 h-5" />
          </button>

          <button className="p-2 rounded-lg hover:bg-gray-100 transition-colors">
            <Moon className="w-5 h-5 text-gray-600" />
          </button>
          
          <button className="p-1.5 rounded-full hover:bg-gray-100 transition-colors">
            <div className="w-8 h-8 bg-gray-300 rounded-full flex items-center justify-center">
              <User className="w-5 h-5 text-gray-600" />
            </div>
          </button>
        </div>
      </div>
    </header>
  );
}

export default Header;
