// Mock movie data for the application
export interface Movie {
  id: number;
  title: string;
  posterUrl: string;
  backdropUrl: string;
  rating: number;
  releaseYear: string;
  genre: string[];
  description: string;
  duration: string;
  director: string;
  cast: string[];
}

export const mockMovies: Movie[] = [
  {
    id: 1,
    title: "The Quantum Paradox",
    posterUrl: "https://images.unsplash.com/photo-1687985826611-80b714011d0b?w=500&h=750&fit=crop",
    backdropUrl: "https://images.unsplash.com/photo-1687985826611-80b714011d0b?w=1920&h=1080&fit=crop",
    rating: 8.5,
    releaseYear: "2024",
    genre: ["Science Fiction", "Thriller"],
    description: "A brilliant physicist discovers a way to manipulate time, but soon realizes that every change to the past creates dangerous ripples in reality.",
    duration: "2h 28min",
    director: "Christopher Nolan",
    cast: ["John David Washington", "Emily Blunt", "Oscar Isaac"]
  },
  {
    id: 2,
    title: "Midnight in Paris Redux",
    posterUrl: "https://images.unsplash.com/photo-1669447572791-a715a72b3f41?w=500&h=750&fit=crop",
    backdropUrl: "https://images.unsplash.com/photo-1669447572791-a715a72b3f41?w=1920&h=1080&fit=crop",
    rating: 7.8,
    releaseYear: "2024",
    genre: ["Romance", "Drama"],
    description: "Two strangers meet by chance in Paris and spend one magical night exploring the city, discovering love and themselves in the process.",
    duration: "1h 52min",
    director: "Richard Linklater",
    cast: ["Timothée Chalamet", "Florence Pugh"]
  },
  {
    id: 3,
    title: "Shadow Protocol",
    posterUrl: "https://images.unsplash.com/photo-1761948245185-fc300ad20316?w=500&h=750&fit=crop",
    backdropUrl: "https://images.unsplash.com/photo-1761948245185-fc300ad20316?w=1920&h=1080&fit=crop",
    rating: 8.2,
    releaseYear: "2024",
    genre: ["Action", "Thriller"],
    description: "An elite operative must go rogue to stop a global conspiracy that threatens to destabilize world governments.",
    duration: "2h 15min",
    director: "Denis Villeneuve",
    cast: ["Tom Hardy", "Charlize Theron", "Idris Elba"]
  },
  {
    id: 4,
    title: "The Last Cinema",
    posterUrl: "https://images.unsplash.com/photo-1616527546362-bf6b7f80a751?w=500&h=750&fit=crop",
    backdropUrl: "https://images.unsplash.com/photo-1616527546362-bf6b7f80a751?w=1920&h=1080&fit=crop",
    rating: 7.5,
    releaseYear: "2023",
    genre: ["Drama", "Comedy"],
    description: "A struggling movie theater owner fights to keep his historic cinema alive in the age of streaming services.",
    duration: "1h 58min",
    director: "Greta Gerwig",
    cast: ["Paul Rudd", "Margot Robbie", "Bill Murray"]
  },
  {
    id: 5,
    title: "Starlight Chronicles",
    posterUrl: "https://images.unsplash.com/photo-1687985826611-80b714011d0b?w=500&h=750&fit=crop&sat=-50",
    backdropUrl: "https://images.unsplash.com/photo-1687985826611-80b714011d0b?w=1920&h=1080&fit=crop&sat=-50",
    rating: 8.9,
    releaseYear: "2024",
    genre: ["Science Fiction", "Adventure"],
    description: "In a distant galaxy, a team of explorers must find a new home for humanity before Earth becomes uninhabitable.",
    duration: "2h 45min",
    director: "James Cameron",
    cast: ["Zendaya", "Michael B. Jordan", "Lupita Nyong'o"]
  },
  {
    id: 6,
    title: "Echoes of Silence",
    posterUrl: "https://images.unsplash.com/photo-1620177088258-c84147ee601f?w=500&h=750&fit=crop",
    backdropUrl: "https://images.unsplash.com/photo-1620177088258-c84147ee601f?w=1920&h=1080&fit=crop",
    rating: 7.3,
    releaseYear: "2023",
    genre: ["Drama", "Mystery"],
    description: "A deaf composer creates a symphony that somehow allows her to hear the thoughts of those around her.",
    duration: "2h 05min",
    director: "Yorgos Lanthimos",
    cast: ["Emma Stone", "Willem Dafoe"]
  },
  {
    id: 7,
    title: "Velocity",
    posterUrl: "https://images.unsplash.com/photo-1761948245185-fc300ad20316?w=500&h=750&fit=crop&sat=-30",
    backdropUrl: "https://images.unsplash.com/photo-1761948245185-fc300ad20316?w=1920&h=1080&fit=crop&sat=-30",
    rating: 7.9,
    releaseYear: "2024",
    genre: ["Action", "Crime"],
    description: "A getaway driver is forced to work for a crime boss when his brother is kidnapped, racing against time to save him.",
    duration: "1h 48min",
    director: "Edgar Wright",
    cast: ["Ryan Gosling", "Ana de Armas"]
  },
  {
    id: 8,
    title: "Beyond the Horizon",
    posterUrl: "https://images.unsplash.com/photo-1696331419614-ec358a9e9963?w=500&h=750&fit=crop",
    backdropUrl: "https://images.unsplash.com/photo-1696331419614-ec358a9e9963?w=1920&h=1080&fit=crop",
    rating: 8.7,
    releaseYear: "2024",
    genre: ["Drama", "Adventure"],
    description: "A documentary filmmaker travels to remote villages to capture stories of resilience and hope in the face of climate change.",
    duration: "2h 12min",
    director: "Chloé Zhao",
    cast: ["Frances McDormand", "Sterling K. Brown"]
  }
];

// Function to get random movies
export function getRandomMovies(count: number): Movie[] {
  const shuffled = [...mockMovies].sort(() => 0.5 - Math.random());
  return shuffled.slice(0, count);
}

// Function to get movie by ID
export function getMovieById(id: number): Movie | undefined {
  return mockMovies.find(movie => movie.id === id);
}

// Function to search movies
export function searchMovies(query: string): Movie[] {
  const lowerQuery = query.toLowerCase();
  return mockMovies.filter(movie => 
    movie.title.toLowerCase().includes(lowerQuery) ||
    movie.description.toLowerCase().includes(lowerQuery) ||
    movie.genre.some(g => g.toLowerCase().includes(lowerQuery))
  );
}

// Function to get recommendations (similar movies)
export function getRecommendations(movieId: number): Movie[] {
  const movie = getMovieById(movieId);
  if (!movie) return [];
  
  // Find movies with similar genres
  return mockMovies
    .filter(m => m.id !== movieId && m.genre.some(g => movie.genre.includes(g)))
    .slice(0, 6);
}
