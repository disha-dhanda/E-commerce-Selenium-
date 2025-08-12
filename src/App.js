import React, { useState, useEffect } from "react";
import axios from "axios";
import "./styles.css";  // Import the CSS file

const BASE_URL = "http://127.0.0.1:5000";

const App = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [content, setContent] = useState("");
  const [posts, setPosts] = useState([]);
  const [token, setToken] = useState(localStorage.getItem("token") || "");

  useEffect(() => {
    fetchPosts();
  }, []);

  const registerUser = async () => {
    try {
      await axios.post(`${BASE_URL}/register`, { email, password });
      alert("User registered successfully!");
    } catch (error) {
      alert("Error registering user");
    }
  };

  const loginUser = async () => {
    try {
      const response = await axios.post(`${BASE_URL}/login`, { email, password });
      setToken(response.data.access_token);
      localStorage.setItem("token", response.data.access_token);
      alert("Login Successful");
    } catch (error) {
      alert("Invalid credentials");
    }
  };

  const createPost = async () => {
    try {
      await axios.post(
        `${BASE_URL}/posts`,
        { content },
        { headers: { Authorization: `Bearer ${token}` } }
      );
      alert("Post Created!");
      fetchPosts();
    } catch (error) {
      alert("Error creating post");
    }
  };

  const fetchPosts = async () => {
    try {
      const response = await axios.get(`${BASE_URL}/posts`);
      setPosts(response.data);
    } catch (error) {
      console.error("Error fetching posts", error);
    }
  };

  return (
    <div className="container">
      <h1>Social Media App</h1>
      <div>
        <input type="email" placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} />
        <input type="password" placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)} />
        <button onClick={registerUser}>Register</button>
        <button onClick={loginUser}>Login</button>
      </div>

      <div>
        <textarea placeholder="Write your post here..." value={content} onChange={(e) => setContent(e.target.value)}></textarea>
        <button onClick={createPost} disabled={!token}>Create Post</button>
      </div>

      <div className="posts">
        <h2>All Posts</h2>
        {posts.map((post, index) => (
          <div key={index} className="post">
            <p><strong>{post.author}</strong>: {post.content}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default App;
