/**
 * Express Application — Lab 04: Docker Essentials
 * =================================================
 * A simple Node.js Express web application used to
 * demonstrate containerization with Docker.
 */

const express = require('express');
const app = express();
const port = 3000;

// Root endpoint — returns a greeting message
app.get('/', (req, res) => {
    res.send('Hello from Node.js Docker!');
});

// Health check endpoint for container monitoring
app.get('/health', (req, res) => {
    res.json({ status: 'healthy' });
});

// Start the server on the configured port
app.listen(port, () => {
    console.log(`Server running on port ${port}`);
});
