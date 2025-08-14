<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\ImageDataset;

class ImageViewerController extends Controller
{
    //
    public function index()
    {
        return view('pages.index');
    }

    public function imageByMonth($month)
    {
        $dataset = ImageDataset::whereMonth('created_at', $month)->get();
        return view('pages.list', compact('month', 'dataset'));
    }

}
