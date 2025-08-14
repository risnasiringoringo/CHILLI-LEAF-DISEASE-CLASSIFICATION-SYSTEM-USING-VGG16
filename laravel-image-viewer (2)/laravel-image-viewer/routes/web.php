<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\ImageViewerController;

// Route::get('/', function () {
//     return view('welcome');
// });

Route::get('/', [ImageViewerController::class, 'index'])->name('image-viewer');

Route::get('/{month}', [ImageViewerController::class, 'imageByMonth'])->name('image-by-month');
