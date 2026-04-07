// Import builtin NodeJS modules to instantiate the service
const https         = require('https');
const {routesInit}  = require('./src/routes');

// Import the express module
const express = require("express");

// Instantiate an Express application
const app = express();

// Create a NodeJS HTTPS listener on port 4000 that points to the Express app
// Use a callback function to tell when the server is created.
https
  .createServer(app)
  .listen(4000, ()=>{
    console.log('server is runing at port 4000')
  });

routesInit(app);
