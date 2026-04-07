const express = require('express');
const router  = express.Router();
const {getSolution} = require('../controllers/solution.controller');

router.get('/', getSolution);

module.export = {router};
