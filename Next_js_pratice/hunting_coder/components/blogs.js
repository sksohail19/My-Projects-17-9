// pages/index.js
import { useState } from 'react';

const topics = [
  {
    name: "Next.js",
    description: "A React framework for server-side rendering and static site generation.",
    features: [
      "File-based routing",
      "API routes",
      "Static site generation (SSG)",
      "Server-side rendering (SSR)"
    ]
  },
  {
    name: "ServiceNow",
    description: "A cloud-based platform for IT service management and business automation.",
    features: [
      "Incident management",
      "Workflow automation",
      "Service catalog",
      "Asset management"
    ]
  },
  {
    name: "React.js",
    description: "A JavaScript library for building user interfaces.",
    features: [
      "Component-based architecture",
      "Virtual DOM",
      "Hooks for state management",
      "Unidirectional data flow"
    ]
  },
  {
    name: "Node.js",
    description: "A JavaScript runtime built on Chrome's V8 engine for building scalable network applications.",
    features: [
      "Event-driven architecture",
      "Non-blocking I/O",
      "NPM for package management",
      "Cross-platform compatibility"
    ]
  }
];

export default function Home() {
  const [searchQuery, setSearchQuery] = useState('');
  const [result, setResult] = useState(null);

  const handleSearch = () => {
    const foundTopic = topics.find(
      (topic) => topic.name.toLowerCase() === searchQuery.toLowerCase()
    );
    setResult(foundTopic || { message: "Topic not found" });
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif' }}>
      <h1>Topic Search</h1>
      <input
        type="text"
        placeholder="Enter topic name"
        value={searchQuery}
        onChange={(e) => setSearchQuery(e.target.value)}
        style={{ padding: '10px', width: '300px' }}
      />
      <button onClick={handleSearch} style={{ padding: '10px', marginLeft: '10px' }}>
        Search
      </button>

      {result && (
        <div style={{ marginTop: '20px' }}>
          {result.message ? (
            <p>{result.message}</p>
          ) : (
            <div>
              <h2>{result.name}</h2>
              <p>{result.description}</p>
              <h3>Features:</h3>
              <ul>
                {result.features.map((feature, index) => (
                  <li key={index}>{feature}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
