<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class ImageDataset extends Model
{
    use HasFactory;
    //
    protected $fillable = [
        'name',
        'url',
        'description',
    ];

    protected $table = 'image_datasets';
}
