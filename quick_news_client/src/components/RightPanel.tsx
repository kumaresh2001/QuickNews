import { Plus } from 'lucide-react';

function RightPanel() {
  const topics = [
    { name: 'Artificial Intelligence', color: 'bg-blue-500' },
    { name: 'Machine Learning', color: 'bg-cyan-500' },
    { name: 'Climate Tech', color: 'bg-green-500' },
    { name: 'Venture Capital', color: 'bg-purple-500' },
    { name: 'Blockchain', color: 'bg-orange-500' },
    { name: 'Healthcare', color: 'bg-pink-500' },
  ];

  const trending = [
    { title: 'GPT-5 Release', articles: '12.5K articles', icon: '🔴', color: 'text-red-500' },
    { title: 'Fed Rate Decision', articles: '8.3K articles', icon: '📊', color: 'text-blue-500' },
    { title: 'Climate Summit', articles: '6.7K articles', icon: '🌍', color: 'text-green-500' },
    { title: 'SpaceX Launch', articles: '5.2K articles', icon: '🚀', color: 'text-purple-500' },
  ];

  return (
    <aside className="w-80 bg-white border-l border-gray-200 p-6 overflow-y-auto h-screen sticky top-0">
      <div className="mb-8">
        <div className="flex items-center justify-between mb-4">
          <h3 className="font-bold text-gray-900">Topics You Follow</h3>
        </div>

        <div className="flex flex-wrap gap-2 mb-3">
          {topics.map((topic) => (
            <span
              key={topic.name}
              className={`${topic.color} text-white text-xs font-semibold px-3 py-1.5 rounded-full`}
            >
              {topic.name}
            </span>
          ))}
        </div>

        <button className="text-sm text-blue-600 font-medium hover:text-blue-700 flex items-center gap-1">
          <Plus className="w-4 h-4" />
          Add more topics
        </button>
      </div>

      <div className="mb-8">
        <h3 className="font-bold text-gray-900 mb-4">Trending Now</h3>
        <div className="space-y-3">
          {trending.map((item) => (
            <div
              key={item.title}
              className="flex items-start gap-3 p-3 rounded-lg hover:bg-gray-50 transition-colors cursor-pointer"
            >
              <span className="text-2xl">{item.icon}</span>
              <div className="flex-1">
                <h4 className="font-semibold text-sm text-gray-900 mb-0.5">
                  {item.title}
                </h4>
                <p className="text-xs text-gray-500">{item.articles}</p>
              </div>
            </div>
          ))}
        </div>
      </div>


      <div className="mt-8 bg-gray-50 rounded-xl p-4">
        <h4 className="font-semibold text-gray-900 mb-3">Your Reading Stats</h4>
        <div className="space-y-2">
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Articles Read</span>
            <span className="font-semibold text-gray-900">127</span>
          </div>
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Reading Time</span>
            <span className="font-semibold text-gray-900">18h 24m</span>
          </div>
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Streak</span>
            <span className="font-semibold text-gray-900">12 days</span>
          </div>
        </div>
      </div>
    </aside>
  );
}

export default RightPanel;
