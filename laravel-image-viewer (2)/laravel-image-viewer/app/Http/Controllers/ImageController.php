<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Validator;
use App\Models\ImageDataset;

class ImageController extends Controller
{
    public function postImage(Request $request)
    {
        // Validasi menggunakan Validator::make
        $validator = Validator::make($request->all(), [
            'name' => 'required|string|max:255',
            'image' => 'required|image|mimes:jpeg,png,jpg,gif|max:2048', // File harus berupa gambar
            'description' => 'nullable|string|max:500',
        ]);

        // Cek apakah validasi gagal
        if ($validator->fails()) {
            return response()->json([
                'message' => 'Validation failed',
                'errors' => $validator->errors(),
            ], 422);
        }

        // Proses upload gambar
        $file = $request->file('image');

        // Buat nama unik untuk file
        $fileName = uniqid() . '.' . $file->getClientOriginalExtension();

        // Path tujuan langsung ke public/images
        $finalPath = public_path('images/' . $fileName);

        // Pastikan direktori public/images ada
        if (!file_exists(public_path('images'))) {
            mkdir(public_path('images'), 0777, true); // Buat folder jika belum ada
        }

        // Pindahkan file sementara ke public/images
        $file->move(public_path('images'), $fileName);

        // Simpan data ke database
        $image = ImageDataset::create([
            'name' => $request->input('name'),
            'url' => 'images/' . $fileName, // Simpan path relatif ke database
            'description' => $request->input('description', null),
        ]);

        // Return response
        return response()->json([
            'message' => 'Image uploaded successfully',
            'data' => $image,
        ], 201);
    }
}
