<?php
// api.php

// Set the content type to JSON
header('Content-Type: application/json');

// Simple router
$request_uri = $_SERVER['REQUEST_URI'];
$request_method = $_SERVER['REQUEST_METHOD'];

// Handle /api/scrap endpoint
if ($request_method === 'GET' && strpos($request_uri, '/api/scrap') !== false) {
    // Get 'tag' from query parameters
    $tag = $_GET['tag'] ?? null;
    if (!$tag) {
        http_response_code(400);
        echo json_encode(['status' => 'error', 'message' => 'Missing required parameter: tag']);
        exit;
    }

    // Get 'limit' from query parameters, with a default value and type conversion
    $limit = $_GET['limit'] ?? 50;
    if (!is_numeric($limit)) {
        http_response_code(400);
        echo json_encode(['status' => 'error', 'message' => 'Invalid limit parameter: must be an integer']);
        exit;
    }
    $limit = (int)$limit;

    // Execute the Python scraper script
    $command = "python3 run_scraper.py " . escapeshellarg($tag) . " " . escapeshellarg($limit);
    $output = shell_exec($command);
    $results = json_decode($output, true);

    if ($results === null) {
        http_response_code(500);
        echo json_encode(['status' => 'error', 'message' => 'Failed to get a valid response from the scraper script.']);
        exit;
    }

    echo json_encode(['status' => 'ok', 'count' => count($results), 'data' => $results]);
}
// Handle /api/process endpoint
elseif ($request_method === 'POST' && strpos($request_uri, '/api/process') !== false) {
    // Get data from POST request
    $json_data = file_get_contents('php://input');
    $data = json_decode($json_data, true);

    if (json_last_error() !== JSON_ERROR_NONE) {
        http_response_code(415);
        echo json_encode(['status' => 'error', 'message' => 'Invalid request: Content-Type must be application/json']);
        exit;
    }

    if (!isset($data['reels']) || !is_array($data['reels'])) {
        http_response_code(400);
        echo json_encode(['status' => 'error', 'message' => 'Missing or invalid "reels" key in JSON payload']);
        exit;
    }

    $reels = $data['reels'];

    // Execute the Python processor script
    $command = "python3 run_processor.py " . escapeshellarg(json_encode($reels));
    $output = shell_exec($command);
    $results = json_decode($output, true);

    if ($results === null) {
        http_response_code(500);
        echo json_encode(['status' => 'error', 'message' => 'Failed to get a valid response from the processor script.']);
        exit;
    }

    echo json_encode([
        'status' => 'ok',
        'statistics' => $results['statistics'],
        'processed_data' => $results['processed_data']
    ]);
}
// Handle root endpoint or any other requests
else {
    echo json_encode(['status' => 'ok', 'message' => 'OKComputer_Instagram Reels Scraper API is running!']);
}
