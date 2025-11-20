import { useState, useEffect } from 'react';
import ArticleCard from './ArticleCard';
import { Filter } from 'lucide-react';


interface ArticleGridProps {
  searchTerm: any;
  setSearchTerm: (fn: any) => void;
}

interface Article {
  id: number;
  category: string;
  image_url: string;
  title: string;
  description: string;
  source: string;
  time: string;
  readTime: string;
  published_at: string;
  url: string;
}

function ArticleGrid({searchTerm}:ArticleGridProps) {

  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [articles, setArticles] = useState<Article[]>([]);
  const [selectedFilter, setSelectedFilter] = useState('All');
  const [category, setCategory] = useState('All');
  const [filters, setFilters] = useState({
    search: "",
    searchBy: "title",
    sort: "latest",
  });
  const [sortOrder, setSortOrder] = useState('desc');

  let filteredArticles = articles;

  let SampleArticles = [
    {
      id: 1,
      category: 'AI',
      image_url: 'https://images.pexels.com/photos/8386440/pexels-photo-8386440.jpeg?auto=compress&cs=tinysrgb&w=600',
      title: 'OpenAI Launches GPT-5 with Revolutionary Reasoning Capabilities',
      description: 'The latest iteration of GPT introduces advanced reasoning abilities that allow the model to solve complex problems with unprecedented accuracy...',
      source: 'TechCrunch',
      time: '2 hours ago',
      readTime: '5 min read',
      published_at: '2024-06-10T10:00:00Z',
      url: 'https://techcrunch.com/openai-launches-gpt-5'
    },
    {
      id: 2,
      category: 'Finance',
      image_url: 'https://images.pexels.com/photos/159888/pexels-photo-159888.jpeg?auto=compress&cs=tinysrgb&w=600',
      title: 'Global Markets Rally as Fed Signals Rate Cut in Q2 2024',
      description: 'Major stock indices reach new highs following the Federal Reserve\'s announcement of potential interest rate cuts. This move could provide significant...',
      source: 'Bloomberg',
      time: '4 hours ago',
      readTime: '4 min read',
      published_at: '2024-06-10T10:00:00Z',
      url: 'https://techcrunch.com/openai-launches-gpt-5'
    },
    {
      id: 3,
      category: 'Health',
      image_url: 'https://images.pexels.com/photos/4386467/pexels-photo-4386467.jpeg?auto=compress&cs=tinysrgb&w=600',
      title: 'Breakthrough Cancer Treatment Shows 90% Success Rate in Trials',
      description: 'Researchers at Johns Hopkins have developed a novel immunotherapy approach that demonstrates remarkable effectiveness against multiple cancer...',
      source: 'Medical News',
      time: '6 hours ago',
      readTime: '6 min read',
      published_at: '2024-06-10T10:00:00Z',
      url: 'https://techcrunch.com/openai-launches-gpt-5'
    },
    {
      id: 4,
      category: 'Startups',
      image_url: 'https://images.pexels.com/photos/7688336/pexels-photo-7688336.jpeg?auto=compress&cs=tinysrgb&w=600',
      title: 'Climate Tech Startup Raises $200M Series B to Scale Carbon Capture',
      description: 'CleanAir Technologies secured major funding from leading venture capital firms to expand its direct air capture facilities. The company\'s innovative...',
      source: 'VentureBeat',
      time: '8 hours ago',
      readTime: '5 min read',
      published_at: '2024-06-10T10:00:00Z',
      url: 'https://techcrunch.com/openai-launches-gpt-5'
    },
  ];
    const fetchBlogs = async () => {
      try {
        const url = new URL("http://127.0.0.1:5000/getBlogs");
        if(filters.search != "") {
          url.searchParams.append("search", filters.search);
        }
        if(category !== ''){
          url.searchParams.append("tag", category);
        }
        if(sortOrder !== ''){
          url.searchParams.append("sort_order", sortOrder);
        }
        if(searchTerm !== ''){
          url.searchParams.append("searchTerm", searchTerm);
        }
        const response = await fetch(url);
        if (!response.ok) {
          throw new Error("Failed to fetch blogs");
        }
        const data = await response.json();
        setArticles(data);
      } catch (err: any) {
        setError(err.message);
        setArticles(SampleArticles);
      } finally {
        setLoading(false);
      }
    };

  useEffect(() => {
    fetchBlogs();
  }, [category,sortOrder,searchTerm]);

  if (loading) return <p>Loading articles...</p>;
  if (error) return <p className="text-red-500">{error}</p>;
  return (
    <>
      <div className="flex gap-4 mb-6">
        <button
          onClick={() => setCategory('All')}
          className={`px-4 py-2 rounded-lg font-medium transition-colors ${selectedFilter === 'All'
              ? 'bg-blue-600 text-white'
              : 'bg-white text-gray-700 hover:bg-gray-100'
            }`}
        >
          All
        </button>
        {['Business', 'Entertainment', 'General', 'Health'].map((filter) => (
          <button
            key={filter}
            onClick={() => setCategory(filter)}
            className={`px-4 py-2 rounded-lg font-medium transition-colors ${selectedFilter === filter
                ? 'bg-blue-600 text-white'
                : 'bg-white text-gray-700 hover:bg-gray-100'
              }`}
          >
            {filter}
          </button>
        ))}
      </div>

      <div>
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-semibold text-gray-900">
            {filteredArticles.length} articles
          </h2>
          <div className="flex items-center gap-2">
            <select value={sortOrder} id='sortOrder' onChange={(e)=>{setSortOrder(e.target.value)}} className="px-3 py-1.5 text-sm border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500">
              <option value="desc">Latest</option>
              <option value="asc">Oldest</option>
            </select>
          </div>
        </div>

        <div className="grid grid-cols-2 gap-6">
          {filteredArticles.map((article) => (
            <ArticleCard key={article.id} article={article} />
          ))}
        </div>
      </div>
    </>
  );
}

export default ArticleGrid;
