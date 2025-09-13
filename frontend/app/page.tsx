export default function Home() {
  return (
    <div className="space-y-6">
      <div className="text-center">
        <h2 className="text-3xl font-bold text-gray-900 mb-4">
          Welcome to Fiction Supporter
        </h2>
        <p className="text-lg text-gray-600 mb-8">
          Your AI-powered writing assistant for novels and screenplays
        </p>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-lg shadow-sm border">
          <h3 className="text-xl font-semibold mb-2">Scenes</h3>
          <p className="text-gray-600 mb-4">
            Create and manage your story scenes
          </p>
          <button className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
            View Scenes
          </button>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow-sm border">
          <h3 className="text-xl font-semibold mb-2">Materials</h3>
          <p className="text-gray-600 mb-4">
            Organize characters, locations, and concepts
          </p>
          <button className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700">
            Manage Materials
          </button>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow-sm border">
          <h3 className="text-xl font-semibold mb-2">AI Assistant</h3>
          <p className="text-gray-600 mb-4">
            Get AI-powered writing suggestions
          </p>
          <button className="bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700">
            Try AI Features
          </button>
        </div>
      </div>
    </div>
  )
}