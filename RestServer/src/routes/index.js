const path = require('path');
const {general} = require('../configs/general.config');

var routesInit = (app) => {
  // Simple health check
  app.get('/health-check', (req, res) => res.sendStatus(200));

  // Stick default language into request
  app.use(function (req, res, next) {
    if(req && !req.UserLanguage) req.UserLanguage = general.DEFAULT_LANGUAGE;
    next()
  })

  // Generic routes by type
  app.use('/RosalindProblem/', require('./rosalindProblem.route'));
  app.use('/RosalindSolution/', require('./rosalindSolution.route'));

  // All other routes should return a 404
  app.route('/*').get(errors[404]);
}

module.exports = {routesInit};
